/* =====================================
   Datenschutz-Hinweis (kein Einwilligungsbanner nötig: nichts Einwilligungspflichtiges eingebunden)
   acceptCookies()/declineCookies() bleiben für alte Seiten erhalten und tun dasselbe wie „Verstanden“.
   ===================================== */
(function () {
    // Zähler sofort starten – nicht erst nach „Verstanden“ (GoatCounter ist cookielos, keine Einwilligung nötig).
    loadGoatCounter();
    klicksZaehlen();
    const consent = localStorage.getItem('cookieConsent');
    if (!consent) {
        showBanner();
    } else {
        applyConsent(consent);
    }
})();

function showBanner() {
    const banner = document.getElementById('cookieBanner');
    if (banner) {
        // Ehrlicher Hinweis statt Auswahl: Es gibt nichts Einwilligungspflichtiges (GoatCounter ist cookielos).
        // Der Text wird hier zentral gesetzt – so muss keine der vielen Seiten einzeln geändert werden.
        const text = banner.querySelector('.cookie-text');
        const knoepfe = banner.querySelector('.cookie-buttons');
        if (text) {
            text.innerHTML = '<strong>Hinweis zum Datenschutz</strong><br>' +
                'Wir nutzen nur technisch nötige Speicherung und eine cookielose, anonyme Besucherzählung. ' +
                'Werbe- oder Tracking-Cookies gibt es nicht. Mehr dazu in der <a href="/datenschutz.html">Datenschutzerklärung</a> ' +
                'und der <a href="/cookie-richtlinie.html">Cookie-Richtlinie</a>.';
        }
        if (knoepfe) {
            knoepfe.innerHTML = '<button class="cookie-btn cookie-accept" type="button">Verstanden</button>';
            knoepfe.querySelector('button').addEventListener('click', hinweisGesehen);
        }
        banner.classList.add('show');
    }
}

function hinweisGesehen() {
    localStorage.setItem('cookieConsent', 'hinweis');
    applyConsent('hinweis');
    hideBanner();
}

function hideBanner() {
    const banner = document.getElementById('cookieBanner');
    if (banner) {
        banner.classList.remove('show');
    }
}

function acceptCookies() {
    localStorage.setItem('cookieConsent', 'all');
    applyConsent('all');
    hideBanner();
}

function declineCookies() {
    localStorage.setItem('cookieConsent', 'essential');
    applyConsent('essential');
    hideBanner();
}

function applyConsent(level) {
    // GoatCounter: cookiefreie, anonyme Reichweitenmessung.
    // Rechtsgrundlage: Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse).
    // Es werden keine Cookies gesetzt und keine Endgeräte-Informationen gespeichert,
    // daher greift § 25 Abs. 1 TDDDG hier nicht.
    loadGoatCounter();

    // Derzeit sind keine einwilligungspflichtigen Dienste eingebunden.
    // Wird später ein Werbenetzwerk ergänzt, gehört der Aufruf hier hinein
    // UND muss vorher in Datenschutzerklärung und Cookie-Richtlinie beschrieben werden.
}

/* =====================
   Tracking & Werbung
   ===================== */
function loadGoatCounter() {
    if (window.goatcounterLoaded) return;
    const s = document.createElement('script');
    s.async = true;
    s.src = "https://gc.zgo.at/count.js";
    s.setAttribute("data-goatcounter", "https://pauleheissta.goatcounter.com/count");
    document.head.appendChild(s);
    window.goatcounterLoaded = true;
    console.log('✓ GoatCounter geladen (anonym)');
}

/* =====================
   Klickzählung (seit 11.12.2026)
   Zählt anonym, WELCHER Link oder Knopf angeklickt wurde – als GoatCounter-Ereignis „klick:<Ziel>“,
   z. B. klick:creator.lernolotl.de/fuer/vorschule/ oder klick:amazon.de/dp/…
   Nie Eingaben, nie Suchzusätze (?…), nie E-Mail-Adressen/Telefonnummern.
   Nicht in den Lernspielen (/spiele/) – dort zählt das Spiel nur Start/Ende einer Runde.
   Beschrieben in datenschutz.html (Abschnitt 4) und cookie-richtlinie.html (3.2).
   ===================== */
function klicksZaehlen() {
    if (window.lernolotlKlicks) return;
    window.lernolotlKlicks = true;
    if (location.pathname.indexOf('/spiele/') === 0) return;

    function kurz(t, n) { return (t || '').replace(/\s+/g, ' ').trim().slice(0, n); }

    function ziel(el) {
        if (el.tagName === 'A' && el.getAttribute('href')) {
            let u;
            try { u = new URL(el.href, location.href); } catch (x) { return ''; }
            if (u.protocol === 'mailto:') return 'mail';
            if (u.protocol === 'tel:') return 'telefon';
            if (u.protocol !== 'http:' && u.protocol !== 'https:') return '';
            if (u.host === location.host) {
                return u.pathname + (u.pathname === location.pathname && u.hash ? u.hash : '');
            }
            return u.host.replace(/^www\./, '') + u.pathname;
        }
        const name = el.getAttribute('aria-label') || el.getAttribute('title') || el.textContent;
        return 'knopf:' + (kurz(name, 50) || 'ohne-text');
    }

    document.addEventListener('click', function (e) {
        const el = e.target && e.target.closest ? e.target.closest('a, button, summary, [role=button]') : null;
        if (!el) return;
        const z = ziel(el);
        if (!z) return;
        const gc = window.goatcounter;
        if (!gc || typeof gc.count !== 'function') return;
        try {
            gc.count({
                path: 'klick:' + z.slice(0, 180),
                title: 'Klick auf ' + location.pathname + ': ' + (kurz(el.textContent, 60) || z),
                event: true
            });
        } catch (x) { /* Zählen darf nie etwas kaputt machen */ }
    }, true);
}

/* =====================
   Optional: Consent zurücksetzen für Tests
   ===================== */
// Im Browser-Console aufrufen: resetConsent()
function resetConsent() {
    localStorage.removeItem('cookieConsent');
    location.reload();
}

/* Etsy-Hinweise (Vorlesezeit-Karten, Gefühle-Bundle) am 21.12.2026 entfernt – Etsy wird geschlossen. */

/* =====================================
   Footer Injection
   Footer in HTML-Seiten kann entfernt
   werden – wird hier automatisch gesetzt
   ===================================== */
document.addEventListener('DOMContentLoaded', function () {
    const footerHTML = `
        <footer>
            <p class="footer-brand">Der Lernolotl</p>
            <p class="footer-tagline">Geschichten zum Vorlesen und Mitfühlen</p>

            <div class="footer-links">
                <a href="/buecher/">Bücher</a>
                <a href="/impressum.html">Impressum</a>
                <a href="/datenschutz.html">Datenschutz</a>
                <a href="/cookie-richtlinie.html">Cookie-Richtlinie</a>
                <a href="/kontakt.html">Kontakt</a>
                <a href="/ueber-uns.html">Über uns</a>
                <a href="/fuer-kinder.html">Für Kinder</a>
                <a href="/fuer-erwachsene.html">Für Eltern &amp; Fachkräfte</a>
            </div>

            <div class="footer-info">
                <p style="margin-top: 15px; font-size: 0.85em;">© 2026 Der Lernolotl – Alle Rechte vorbehalten</p>
            </div>
        </footer>
    `;

    // Vorhandenen statischen Footer ersetzen
    const existingFooter = document.querySelector('footer');
    if (existingFooter) {
        existingFooter.outerHTML = footerHTML;
    } else {
        // Fallback: ans Ende von .container hängen
        const container = document.querySelector('.container');
        if (container) {
            container.insertAdjacentHTML('beforeend', footerHTML);
        }
    }
});

/* =====================================
   Handy: „Zur Bibliothek“-Knopf nur als runder Knopf mit Symbol (seit 21.12.2026),
   damit er keine Texte und Knöpfe mehr verdeckt.
   ===================================== */
(function () {
    var st = document.createElement('style');
    st.textContent = '@media (max-width:640px){' +
        '.bib-sticky{padding:0 !important;width:48px;height:48px;justify-content:center;right:10px !important;bottom:10px;opacity:.92}' +
        '.bib-sticky span:not(.bib-ico){position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}' +
        '.bib-sticky .bib-ico{font-size:1.35rem}' +
        'body{padding-bottom:64px}' +
        'table{display:block;max-width:100%;overflow-x:auto}}';
    (document.head || document.documentElement).appendChild(st);
})();

/* =====================================
   Hinweis beim Verlassen der Seite (seit 21.12.2026)
   Kinderseiten-Standard (Seitenstark 6.2): Bevor ein Link zu einer fremden Seite geöffnet wird,
   erscheint ein freundlicher Hinweis mit „Beim Lernolotl bleiben“.
   Nicht im Erwachsenenbereich /buecher/. Keine Daten, nichts gespeichert.
   ===================================== */
(function () {
    if (window.lernolotlAusgang) return;
    window.lernolotlAusgang = true;
    if (location.pathname.indexOf('/buecher/') === 0) return;
    var EIGEN = ['lernolotl.de', 'www.lernolotl.de'];

    function zeige(link, u) {
        var alt = document.getElementById('lz-ausgang');
        if (alt) alt.remove();
        var host = u.host.replace(/^www\./, '');
        var box = document.createElement('div');
        box.id = 'lz-ausgang';
        box.setAttribute('role', 'dialog');
        box.setAttribute('aria-modal', 'true');
        box.setAttribute('aria-labelledby', 'lz-ausgang-titel');
        box.style.cssText = 'position:fixed;inset:0;z-index:99999;background:rgba(20,40,45,.55);display:flex;align-items:center;justify-content:center;padding:18px;font-family:Segoe UI,Tahoma,Geneva,Verdana,sans-serif';
        box.innerHTML =
            '<div style="background:#fff;border-radius:22px;max-width:440px;width:100%;padding:26px 24px;box-shadow:0 14px 40px rgba(0,0,0,.3);text-align:center;color:#333;line-height:1.55">' +
            '<img src="/bilder/lernolotl-ui/winkt.webp" alt="" aria-hidden="true" width="72" height="72" style="display:block;margin:0 auto">' +
            '<h2 id="lz-ausgang-titel" style="color:#2A6F77;font-size:1.35rem;margin:6px 0 10px">Du verlässt jetzt den Lernolotl</h2>' +
            '<p style="margin:0 0 8px">Die nächste Seite ist von jemand anderem: <strong></strong>.<br>Dort gelten andere Regeln.</p>' +
            '<p style="margin:0 0 18px;font-size:.95rem">Bist du ein Kind? Dann frag lieber einen Erwachsenen, bevor du weiterklickst.</p>' +
            '<div style="display:flex;flex-direction:column;gap:10px">' +
            '<button type="button" data-a="bleiben" style="background:#2A9DAB;color:#fff;border:0;border-radius:14px;padding:13px 18px;font-size:1rem;font-weight:700;cursor:pointer">Beim Lernolotl bleiben</button>' +
            '<button type="button" data-a="weiter" style="background:#fff;color:#1a7a86;border:2px solid #2A9DAB;border-radius:14px;padding:11px 18px;font-size:.95rem;font-weight:600;cursor:pointer">Weiter zur anderen Seite</button>' +
            '</div></div>';
        box.querySelector('strong').textContent = host;
        function zu() { box.remove(); document.removeEventListener('keydown', taste); try { link.focus(); } catch (x) {} }
        function taste(e) { if (e.key === 'Escape') zu(); }
        box.addEventListener('click', function (e) {
            var a = e.target.getAttribute && e.target.getAttribute('data-a');
            if (e.target === box || a === 'bleiben') { zu(); return; }
            if (a === 'weiter') {
                zu();
                if (link.target === '_blank') { window.open(u.href, '_blank', 'noopener'); }
                else { location.href = u.href; }
            }
        });
        document.addEventListener('keydown', taste);
        document.body.appendChild(box);
        box.querySelector('[data-a="bleiben"]').focus();
    }

    document.addEventListener('click', function (e) {
        if (e.defaultPrevented || e.button !== 0) return;
        var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
        if (!a || a.hasAttribute('download')) return;
        var u;
        try { u = new URL(a.href, location.href); } catch (x) { return; }
        if (u.protocol !== 'http:' && u.protocol !== 'https:') return;
        if (u.host === location.host || EIGEN.indexOf(u.host) !== -1) return;
        e.preventDefault();
        zeige(a, u);
    });
})();
