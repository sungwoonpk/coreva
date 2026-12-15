// Which topics a reader has marked as read. It lives only in this browser
// (localStorage): no account, no server. A topic is identified by its path,
// such as "/data-ai/paper-gan".

const KEY = 'read';
const EVENT = 'read-change';

function load(): Set<string> {
  try {
    const list: unknown = JSON.parse(localStorage.getItem(KEY) ?? '[]');
    return new Set(Array.isArray(list) ? list.filter((p): p is string => typeof p === 'string') : []);
  } catch {
    return new Set();
  }
}

function save(read: Set<string>) {
  try {
    localStorage.setItem(KEY, JSON.stringify([...read]));
  } catch {
    // Storage may be blocked (private mode). The page still works, nothing is kept.
  }
  window.dispatchEvent(new Event(EVENT));
}

export const readSet = load;

export function setRead(path: string, on: boolean) {
  const read = load();
  if (on) read.add(path);
  else read.delete(path);
  save(read);
}

/** Forget everything read under one subject path, such as "/data-ai". */
export function clearRead(subjectPath: string) {
  const read = load();
  for (const p of read) if (p.startsWith(`${subjectPath}/`)) read.delete(p);
  save(read);
}

/** Call `fn` now and again whenever marks change here or in another tab. */
export function onReadChange(fn: (read: Set<string>) => void) {
  const run = () => fn(load());
  window.addEventListener(EVENT, run);
  window.addEventListener('storage', (e) => {
    if (e.key === KEY || e.key === null) run();
  });
  run();
}
