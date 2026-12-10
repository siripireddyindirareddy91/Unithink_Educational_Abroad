/* Optional, scoped enhancements; no API calls or storage writes. */
(() => {
  const toggle = document.querySelector('[data-ui-menu-toggle]');
  const nav = document.querySelector('[data-ui-nav]');
  if (toggle && nav) {
    nav.classList.add('is-enhanced');
    toggle.hidden = false;
    const close = () => { nav.classList.remove('is-open'); toggle.setAttribute('aria-expanded', 'false'); };
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open)); nav.classList.toggle('is-open', open);
    });
    nav.addEventListener('click', e => { if (e.target.closest('a')) close(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('is-open')) { close(); toggle.focus(); } });
    window.matchMedia('(min-width: 70.001rem)').addEventListener('change', close);
  }
  document.querySelectorAll('[data-ui-dropdown]').forEach(dropdown => {
    dropdown.addEventListener('toggle', () => {
      if (dropdown.open) document.querySelectorAll('[data-ui-dropdown]').forEach(other => { if (other !== dropdown) other.open = false; });
    });
    dropdown.addEventListener('keydown', e => { if (e.key === 'Escape' && dropdown.open) { e.stopPropagation(); dropdown.open = false; dropdown.querySelector('summary').focus(); } });
    document.addEventListener('click', e => { if (!dropdown.contains(e.target)) dropdown.open = false; });
    dropdown.addEventListener('focusout', () => { setTimeout(() => { if (!dropdown.contains(document.activeElement)) dropdown.open = false; }, 0); });
  });
  // Active states are opt-in: never treat this component preview as a production route.
  const active = document.body.dataset.uiActivePath;
  if (active) document.querySelectorAll('[data-ui-nav] a').forEach(a => {
    if (new URL(a.href, location.href).pathname === active) a.setAttribute('aria-current', 'page');
  });
  const form = document.querySelector('[data-ui-demo-form]');
  if (form) form.addEventListener('submit', e => {
    e.preventDefault();
    const status = document.getElementById('form-status');
    if (!form.reportValidity()) return;
    status.hidden = false;
    status.textContent = 'Preview validation passed. Nothing was sent or saved. Use Book a free call to contact Unithink.';
    status.focus();
  });
})();
