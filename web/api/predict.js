// Saves a visitor's 2027 prediction to private storage. Nothing here is shown on the site until it is approved.
import { put } from '@vercel/blob';
const clean = (v, n) => (typeof v == 'string' ? v : '').split(/\s+/).filter(Boolean).join(' ').slice(0, n);
const say = (t, status = 200) => new Response(t, { status, headers: { 'Cache-Control': 'no-store' } });
const seen = new Map();   // a light limit per visitor; the firewall rule is the main one
export async function save(req, store) {
  const from = req.headers.get('origin');
  if (from && from.replace(/^https?:\/\//, '') != req.headers.get('host')) return say('Not allowed', 403);
  let d;
  try { const t = await req.text(); if (t.length > 8000) return say('Too long', 400); d = JSON.parse(t); } catch { return say('Bad request', 400); }
  if (!d || typeof d != 'object') return say('Bad request', 400);
  if (d.website) return say('ok');   // a bot filled the hidden box
  const prediction = clean(d.prediction, 500);
  if (prediction.length < 5) return say('Too short', 400);
  const who = req.headers.get('x-real-ip') || '', now = Date.now(), hits = (seen.get(who) || []).filter(t => now - t < 600000);
  if (hits.length >= 5) return say('Too many', 429);
  if (seen.size > 5000) seen.clear();
  seen.set(who, [...hits, now]);
  const received = new Date(now).toISOString();
  try {
    await store(`predictions/${received.replace(/[:.]/g, '-')}.json`, JSON.stringify({ received, prediction, name: clean(d.name, 80), x_handle: clean(d.x, 41).replace(/^@/, '') }), { access: 'private', addRandomSuffix: true, contentType: 'application/json' });
  } catch (e) { console.error('save failed', e?.name); return say('Could not save', 500); }
  return say('ok');
}
export const POST = req => save(req, put);
