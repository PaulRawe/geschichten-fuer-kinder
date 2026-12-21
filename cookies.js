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
                'Werbe- oder Tracking-Cookies gibt es nicht. Mehr dazu in der <a href="datenschutz.html">Datenschutzerklärung</a> ' +
                'und der <a href="cookie-richtlinie.html">Cookie-Richtlinie</a>.';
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

/* =====================================
   Vorlesezeit-Karten Injection
   Erscheint AM ENDE der Gesprächsanregung-Box
   auf ALLEN Geschichtsseiten automatisch
   ===================================== */
document.addEventListener('DOMContentLoaded', function () {

    const infoBox = document.querySelector('.info-box');

    // Nur wenn info-box vorhanden und Karten-CTA noch nicht drin
    if (!infoBox || document.getElementById('vorlesekarten-cta')) return;

    const kartenCTA = `
        <div id="vorlesekarten-cta" style="
            margin-top: 20px;
            padding-top: 18px;
            border-top: 2px solid rgba(42, 157, 171, 0.25);
        ">
            <div style="
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 16px;
                flex-wrap: wrap;
            ">
                <div style="flex: 1; min-width: 200px;">
                    <div style="
                        font-size: 0.75em;
                        font-weight: 800;
                        color: #2A9DAB;
                        text-transform: uppercase;
                        letter-spacing: 1px;
                        margin-bottom: 5px;
                    ">Anzeige · Tipp für noch mehr Gespräche</div>
                    <div style="
                        color: #78350f;
                        font-size: 0.95em;
                        font-weight: 600;
                        line-height: 1.5;
                    ">Diese Fragen zum Ausdrucken & Laminieren gibt es als <strong style="color: #2A9DAB;">40 Vorlesezeit-Karten</strong> — passend zu jeder Geschichte.</div>
                </div>
                <a href="https://www.etsy.com/de/listing/4466484225/vorlesezeit-karten-40-gesprachskarten"
                   target="_blank"
                   rel="noopener sponsored"
                   style="
                    display: inline-block;
                    background: linear-gradient(135deg, #2A9DAB 0%, #1a7a86 100%);
                    color: white;
                    text-decoration: none;
                    font-weight: 700;
                    font-size: 0.88em;
                    padding: 11px 20px;
                    border-radius: 12px;
                    white-space: nowrap;
                    box-shadow: 0 4px 12px rgba(42,157,171,0.35);
                    transition: transform 0.2s ease, box-shadow 0.2s ease;
                    flex-shrink: 0;
                "
                onmouseover="this.style.transform='translateY(-2px)'; this.style.boxShadow='0 6px 16px rgba(42,157,171,0.45)'"
                onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='0 4px 12px rgba(42,157,171,0.35)'">
                    Auf Etsy ansehen
                </a>
            </div>
        </div>`;

    // Ans Ende der info-box-text hängen (innerhalb der Box)
    const infoBoxText = infoBox.querySelector('.info-box-text');
    if (infoBoxText) {
        infoBoxText.insertAdjacentHTML('beforeend', kartenCTA);
    } else {
        infoBox.insertAdjacentHTML('beforeend', kartenCTA);
    }

    console.log('✓ Vorlesezeit-Karten CTA eingefügt');
});

/* =====================================
   Bundle Auto-Injection
   Erscheint nach der Gesprächsanregung-Box
   nur auf Gefühlsgeschichten-Seiten,
   nur wenn kein Bundle bereits eingebaut ist
   ===================================== */
document.addEventListener('DOMContentLoaded', function () {

    // Nur auf Gefühlsgeschichten-Seiten
    const istGefuehlsseite = window.location.pathname.match(
        /angst|wut|traurigkeit|freude|einsamkeit|dankbarkeit|eifersucht|unsicherheit|mut|geduld|frustration/
    );

    // Nur wenn Bundle noch NICHT im HTML vorhanden
    const bundleBereitsVorhanden = document.getElementById('bundle-auswahl');

    if (istGefuehlsseite && !bundleBereitsVorhanden) {

        const bundleHTML = `
        <div id="bundle-auswahl" style="
            background: linear-gradient(160deg, #1a1a2e 0%, #0f3460 100%);
            border-radius: 25px;
            padding: 40px;
            margin: 40px 0;
            box-shadow: 0 15px 40px rgba(0,0,0,0.25);
            position: relative;
            overflow: hidden;
            opacity: 0;
            transform: translateY(30px);
            transition: opacity 0.6s ease, transform 0.6s ease;
        ">
            <div style="text-align:center; margin-bottom: 25px; position: relative; z-index: 1;">
                <div style="
                    display: inline-block;
                    background: rgba(240,147,251,0.15);
                    border: 1px solid rgba(240,147,251,0.3);
                    color: #f093fb;
                    font-size: 0.78em;
                    font-weight: 700;
                    padding: 5px 16px;
                    border-radius: 20px;
                    text-transform: uppercase;
                    letter-spacing: 1.5px;
                    margin-bottom: 14px;
                ">Anzeige · Komplettpaket · Alle 11 Gefühle</div>
                <div style="
                    color: white;
                    font-size: 1.45em;
                    font-weight: 800;
                    line-height: 1.3;
                    margin-bottom: 10px;
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                ">Diese Geschichte gefällt dir?<br>
                <span style="background: linear-gradient(135deg,#f093fb,#f5576c); -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text;">
                    Alle 11 Gefühle auf einmal
                </span> gibt es als Bundle!</div>
                <p style="color: #94a3b8; font-size: 0.92em; line-height: 1.6; max-width: 540px; margin: 0 auto; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;">
                    Angst · Freude · Wut · Traurigkeit · Mut · Geduld · Eifersucht · Dankbarkeit · Einsamkeit · Frustration · Unsicherheit — alle pädagogisch aufgearbeitet, inkl. Ausmalbildern & Arbeitsblättern. Einmal kaufen, alles drin.
                </p>
            </div>

            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 14px; position: relative; z-index: 1; margin-bottom: 18px;">

                <a href="https://www.etsy.com/de/listing/4460309739/gefuhlsgeschichten-kita-alle-11"
                   target="_blank" rel="noopener sponsored" style="
                    background: rgba(255,255,255,0.06);
                    border: 1px solid rgba(255,255,255,0.1);
                    border-radius: 18px;
                    padding: 22px 18px;
                    text-align: center;
                    text-decoration: none;
                    color: white;
                    display: flex;
                    flex-direction: column;
                    align-items: center;
                    gap: 10px;
                    transition: all 0.3s ease;
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                " onmouseover="this.style.background='rgba(255,255,255,0.11)'; this.style.transform='translateY(-4px)'"
                   onmouseout="this.style.background='rgba(255,255,255,0.06)'; this.style.transform='translateY(0)'">
                    <div style="font-size: 2.2em;">🧸</div>
                    <div style="font-size: 0.75em; font-weight: 700; color: #94a3b8; text-transform: uppercase; letter-spacing: 1px;">Kita · 3–6 Jahre</div>
                    <div style="font-weight: 700; font-size: 0.95em; color: white; line-height: 1.4;">Alle 11 Geschichten<br>Kita-Bundle</div>
                    <div style="background: rgba(102,126,234,0.22); border: 1px solid rgba(102,126,234,0.35); color: #c3cfff; font-size: 0.78em; font-weight: 600; padding: 4px 12px; border-radius: 10px;">11 Pakete · 1 Download</div>
                    <div style="margin-top: 4px; background: linear-gradient(135deg,#667eea 0%,#764ba2 100%); color: white; padding: 11px 16px; border-radius: 11px; font-weight: 700; font-size: 0.87em; width: 100%; box-sizing: border-box;">Jetzt Bundle holen →</div>
                </a>

                <a href="https://www.etsy.com/de/listing/4460310667/gefuhlsgeschichten-grundschule-klasse-12"
                   target="_blank" rel="noopener sponsored" style="
                    background: rgba(255,255,255,0.06);
                    border: 1px solid rgba(255,255,255,0.1);
                    border-radius: 18px;
                    padding: 22px 18px;
                    text-align: center;
                    text-decoration: none;
                    color: white;
                    display: flex;
                    flex-direction: column;
                    align-items: center;
                    gap: 10px;
                    transition: all 0.3s ease;
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                " onmouseover="this.style.background='rgba(255,255,255,0.11)'; this.style.transform='translateY(-4px)'"
                   onmouseout="this.style.background='rgba(255,255,255,0.06)'; this.style.transform='translateY(0)'">
                    <div style="font-size: 2.2em;">✏️</div>
                    <div style="font-size: 0.75em; font-weight: 700; color: #94a3b8; text-transform: uppercase; letter-spacing: 1px;">Klasse 1 & 2</div>
                    <div style="font-weight: 700; font-size: 0.95em; color: white; line-height: 1.4;">Alle 11 Geschichten<br>Klasse 1/2 Bundle</div>
                    <div style="background: rgba(102,126,234,0.22); border: 1px solid rgba(102,126,234,0.35); color: #c3cfff; font-size: 0.78em; font-weight: 600; padding: 4px 12px; border-radius: 10px;">11 Pakete · 1 Download</div>
                    <div style="margin-top: 4px; background: linear-gradient(135deg,#667eea 0%,#764ba2 100%); color: white; padding: 11px 16px; border-radius: 11px; font-weight: 700; font-size: 0.87em; width: 100%; box-sizing: border-box;">Jetzt Bundle holen →</div>
                </a>

                <a href="https://www.etsy.com/de/listing/4460318214/gefuhlsgeschichten-grundschule-klasse-34"
                   target="_blank" rel="noopener sponsored" style="
                    background: rgba(255,255,255,0.06);
                    border: 1px solid rgba(255,255,255,0.1);
                    border-radius: 18px;
                    padding: 22px 18px;
                    text-align: center;
                    text-decoration: none;
                    color: white;
                    display: flex;
                    flex-direction: column;
                    align-items: center;
                    gap: 10px;
                    transition: all 0.3s ease;
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                " onmouseover="this.style.background='rgba(255,255,255,0.11)'; this.style.transform='translateY(-4px)'"
                   onmouseout="this.style.background='rgba(255,255,255,0.06)'; this.style.transform='translateY(0)'">
                    <div style="font-size: 2.2em;">📖</div>
                    <div style="font-size: 0.75em; font-weight: 700; color: #94a3b8; text-transform: uppercase; letter-spacing: 1px;">Klasse 3 & 4</div>
                    <div style="font-weight: 700; font-size: 0.95em; color: white; line-height: 1.4;">Alle 11 Geschichten<br>Klasse 3/4 Bundle</div>
                    <div style="background: rgba(102,126,234,0.22); border: 1px solid rgba(102,126,234,0.35); color: #c3cfff; font-size: 0.78em; font-weight: 600; padding: 4px 12px; border-radius: 10px;">11 Pakete · 1 Download</div>
                    <div style="margin-top: 4px; background: linear-gradient(135deg,#667eea 0%,#764ba2 100%); color: white; padding: 11px 16px; border-radius: 11px; font-weight: 700; font-size: 0.87em; width: 100%; box-sizing: border-box;">Jetzt Bundle holen →</div>
                </a>

            </div>

            <p style="text-align: center; color: #64748b; font-size: 0.82em; position: relative; z-index: 1; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;">
                <span style="color: #4ade80; font-weight: 600;">✅ Sofort-Download als PDF</span> &nbsp;·&nbsp; Einmal kaufen, dauerhaft nutzen
            </p>
        </div>`;

        // Scroll-Observer auf die Info-Box (Gesprächsanregung)
        const infoBox = document.querySelector('.info-box');

        if (infoBox) {
            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        // Bundle nach der Info-Box einfügen
                        infoBox.insertAdjacentHTML('afterend', bundleHTML);

                        // Sanfte Einblend-Animation
                        setTimeout(() => {
                            const bundle = document.getElementById('bundle-auswahl');
                            if (bundle) {
                                bundle.style.opacity = '1';
                                bundle.style.transform = 'translateY(0)';
                            }
                        }, 100);

                        observer.disconnect(); // Nur einmal ausführen
                    }
                });
            }, { threshold: 0.9 }); // 90% der Box muss sichtbar sein

            observer.observe(infoBox);
        }
    }
});

/* =====================================
   Footer Injection
   Footer in HTML-Seiten kann entfernt
   werden – wird hier automatisch gesetzt
   ===================================== */
document.addEventListener('DOMContentLoaded', function () {
    const footerHTML = `
        <footer>
            <p class="footer-brand">Der Lernolotl</p>
            <p class="footer-tagline">Pädagogisch aufgewertete Vorlesegeschichten</p>

            <div class="footer-links">
                <a href="/impressum.html">Impressum</a>
                <a href="/datenschutz.html">Datenschutz</a>
                <a href="/cookie-richtlinie.html">Cookie-Richtlinie</a>
                <a href="/kontakt.html">Kontakt</a>
                <a href="/ueber-uns.html">Über uns</a>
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
            '<div style="font-size:2.4rem" aria-hidden="true">🐾</div>' +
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
