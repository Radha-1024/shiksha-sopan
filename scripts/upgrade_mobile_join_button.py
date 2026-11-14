import os
import glob
import re

workspace_dir = "/Users/radha/.gemini/antigravity/scratch/shiksha-sopan-redesign"
html_files = sorted(glob.glob(os.path.join(workspace_dir, "*.html")))

improved_mobile_nav_css = """      .mobile-menu-toggle {
        display: flex !important;
      }
      .desktop-join-btn {
        display: inline-flex !important;
        font-size: 0.8125rem !important;
        padding: 0.45rem 1rem !important;
        white-space: nowrap !important;
        font-weight: 800 !important;
        letter-spacing: 0.03em !important;
        margin-left: auto !important;
        background: linear-gradient(135deg, #EA580C, #C2410C) !important;
        color: #FFFFFF !important;
        border-radius: 9999px !important;
        box-shadow: 0 2px 8px rgba(234, 88, 12, 0.4) !important;
        text-decoration: none !important;
        align-items: center !important;
        gap: 0.35rem !important;
      }
      .mobile-join-item {
        display: block !important;
        margin-top: 0.75rem !important;
        padding-top: 0.75rem !important;
        border-top: 1.5px solid var(--border-subtle, #E2E8F0) !important;
      }
      .mobile-btn-join {
        display: flex !important;
        width: 100% !important;
        justify-content: center !important;
        align-items: center !important;
        padding: 0.85rem 1.25rem !important;
        font-size: 1rem !important;
        font-weight: 800 !important;
        background: linear-gradient(135deg, #EA580C, #C2410C) !important;
        color: #FFFFFF !important;
        border-radius: var(--radius-md, 8px) !important;
        box-shadow: 0 4px 14px rgba(234, 88, 12, 0.35) !important;
        text-decoration: none !important;
      }"""

close_nav_js = """    function closeMobileNav() {
      const toggle = document.getElementById('mobileMenuToggle');
      const menu = document.getElementById('navLinksMenu');
      if (toggle && menu) {
        toggle.classList.remove('is-open');
        menu.classList.remove('is-active');
        toggle.setAttribute('aria-expanded', 'false');
      }
    }
"""

enhanced_universal_script = """  <!-- Guaranteed navigation for Join Us button and anti-cache protection -->
  <script>
  (function() {
    function routeJoinButtons() {
      var isJoinPage = window.location.pathname.endsWith('join.html') || 
                       window.location.pathname.endsWith('/join') || 
                       window.location.pathname.endsWith('join');

      document.querySelectorAll('a.btn-join-us, a.btn-hero-accent, a.mobile-btn-join, a.desktop-join-btn, a[href*="join.html"], a[href*="shiksha-sopan.org/join"]').forEach(function(btn) {
        if (isJoinPage) {
          btn.setAttribute('href', '#joinForm');
          btn.onclick = function(e) {
            e.preventDefault();
            if (typeof closeMobileNav === 'function') closeMobileNav();
            var target = document.getElementById('joinForm');
            if (target) {
              target.scrollIntoView({ behavior: 'smooth', block: 'start' });
              var inp = document.getElementById('fullName');
              if (inp) setTimeout(function() { inp.focus(); }, 400);
            }
          };
        } else {
          btn.setAttribute('href', 'join.html');
          btn.onclick = function(e) {
            e.preventDefault();
            if (typeof closeMobileNav === 'function') closeMobileNav();
            window.location.href = 'join.html';
          };
        }
      });

      // Auto-close mobile drawer when any link is tapped
      var mobileNav = document.getElementById('navLinksMenu');
      if (mobileNav) {
        mobileNav.querySelectorAll('a').forEach(function(link) {
          link.addEventListener('click', function() {
            if (typeof closeMobileNav === 'function') closeMobileNav();
          });
        });
      }
    }

    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', routeJoinButtons);
    } else {
      routeJoinButtons();
    }
  })();
  </script>
"""

modified = 0

for file_path in html_files:
    if os.path.islink(file_path):
        continue

    filename = os.path.basename(file_path)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    orig = content

    # 1. Ensure closeMobileNav function is present
    if "function closeMobileNav()" not in content:
        if "function toggleMobileNav()" in content:
            content = content.replace("function toggleMobileNav()", close_nav_js + "\n    function toggleMobileNav()")

    # 2. Update CSS for mobile nav button & mobile-btn-join
    # Find the breakpoint block
    pattern = re.compile(
        r'(\.mobile-menu-toggle\s*\{\s*display:\s*flex[^}]*\}\s*'
        r'\.desktop-join-btn\s*\{[^}]*\}\s*'
        r'\.mobile-join-item\s*\{[^}]*\}\s*'
        r'\.mobile-btn-join\s*\{[^}]*\})',
        re.DOTALL
    )
    if pattern.search(content):
        content = pattern.sub(improved_mobile_nav_css, content)

    # 3. Replace the older universal script with enhanced universal script
    old_script_pattern = re.compile(r'<!-- Guaranteed navigation for Join Us button and anti-cache protection -->.*?<\/script>', re.DOTALL)
    if old_script_pattern.search(content):
        content = old_script_pattern.sub(enhanced_universal_script.strip(), content)
    else:
        if "</body>" in content:
            content = content.replace("</body>", enhanced_universal_script + "</body>")

    # 4. In join.html, ensure breadcrumb responsive styling is perfect
    if filename == "join.html":
        if ".breadcrumb-inner {" in content and "justify-content: space-between" not in content:
            content = content.replace(
                ".breadcrumb-inner {\n        flex-direction: column !important;\n        align-items: flex-start !important;\n        gap: 0.5rem !important;\n      }",
                """.breadcrumb-inner {
        flex-direction: row !important;
        justify-content: space-between !important;
        align-items: center !important;
        flex-wrap: wrap !important;
        gap: 0.75rem !important;
      }
      .btn-back-home {
        display: inline-flex !important;
        padding: 0.45rem 1rem !important;
        font-size: 0.8125rem !important;
        font-weight: 700 !important;
        background: #E0F2FE !important;
        color: #0369A1 !important;
        border-radius: 9999px !important;
        border: 1px solid #BAE6FD !important;
        text-decoration: none !important;
      }"""
            )

    if content != orig:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        modified += 1
        print(f"Upgraded {filename}")
    else:
        print(f"No match in {filename}")

print(f"\nTotal files updated: {modified}")
