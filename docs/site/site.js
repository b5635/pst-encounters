// Before and after pictures: drag the handle, or press a caption to see that side whole.
for (const box of document.querySelectorAll('.vs')) {
  const range = box.querySelector('input'), pic = box.querySelector('.pic');
  const set = () => pic.style.setProperty('--x', range.value + '%');
  range.addEventListener('input', set);
  box.querySelectorAll('figcaption span').forEach((s, i) => s.addEventListener('click', () => { range.value = i ? 0 : 100; set(); }));
}
// The Areas menu closes when you press somewhere else or hit Escape.
const menu = document.querySelector('.bar details');
document.addEventListener('click', e => { if (!menu.contains(e.target)) menu.open = false; });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); } });
// Console lines get a copy button.
for (const pre of document.querySelectorAll('.cmd pre')) {
  const b = document.createElement('button');
  b.textContent = 'Copy';
  b.addEventListener('click', async () => { await navigator.clipboard.writeText(pre.textContent); b.textContent = 'Copied'; setTimeout(() => { b.textContent = 'Copy'; }, 1500); });
  pre.after(b);
}
