# One-off edit: adds Scanlike to index.html (en) and vi/index.html (vi). Run from the repo root.
import re

T = {
 'en': dict(
  P='', SUB='',
  title=('Catch the Cow and Cashew: iPhone apps by Võ Hoài Tâm', 'Catch the Cow, Scanlike and Cashew: iPhone apps by Võ Hoài Tâm'),
  desc=('Two free iPhone apps by Võ Hoài Tâm: Catch the Cow, a cowboy lasso game, and Cashew, an offline expense tracker and budget planner.',
        'Three free iPhone apps by Võ Hoài Tâm: Catch the Cow, a cowboy lasso game; Scanlike, a PDF scanner with text recognition; and Cashew, an offline expense tracker.'),
  ogdesc=('A cowboy lasso game and an offline money tracker for iPhone. Both free, no account needed.',
          'A cowboy lasso game, a PDF scanner and an offline money tracker for iPhone. All free, no account needed.'),
  menu_label='Scanlike',
  menu=[('App site', 'Scanning, search and export', 'index'), ('Support', 'Questions and help', 'support'), ('Privacy policy', 'Pages stay on your iPhone', 'privacy')],
  kicker='3 apps, coming soon to the App Store',
  h1='iPhone game, scanner and budget app',
  lead='Catch the Cow is a cowboy game with 21 kinds of cows. Scanlike turns paper into searchable PDFs. Cashew tracks spending and budgets. All free, no account.',
  hero_alt='Scanlike library search for the word Harbor, listing an invoice, a lease and a receipt',
  h2='Scanlike, a PDF scanner with text recognition',
  sub='Turn receipts, contracts and notes into searchable PDFs. Text is read on your iPhone, so your pages never leave it.',
  link='See the Scanlike site',
  alts=['Edit pages screen with filters, rotate, crop and delete tools',
        'Text screen showing the recognized text of a residential lease, page by page',
        'A four-page apartment lease with Edit, Text and Export buttons'],
  details_h2=('Prices and details for both apps', 'Prices and details for all three apps'),
  cells=['PDF scanner with text recognition', 'Free, with ads and a small watermark', 'Scanlike Pro, one-time purchase',
         'iPhone', 'None needed, reads text offline', 'English and Vietnamese'],
  help=['Support', 'Privacy', 'Terms'],
  close=('Both apps are coming to iPhone', 'All three apps are coming to iPhone'),
  foot_apps='Apps', foot_prices='Prices', lang_link='<a href="vi/index.html" hreflang="vi" lang="vi">Tiếng Việt</a>',
  foot_sl=['App site', 'Support', 'Privacy', 'Terms'],
 ),
 'vi': dict(
  P='../', SUB='vi/',
  title=('Catch the Cow và Cashew: ứng dụng iPhone của Võ Hoài Tâm', 'Catch the Cow, Scanlike và Cashew: ứng dụng iPhone của Võ Hoài Tâm'),
  desc=('Hai ứng dụng iPhone miễn phí của Võ Hoài Tâm: Catch the Cow, game cao bồi quăng dây bắt bò, và Cashew, ứng dụng ghi chép thu chi và lập ngân sách không cần mạng.',
        'Ba ứng dụng iPhone miễn phí của Võ Hoài Tâm: Catch the Cow, game cao bồi bắt bò; Scanlike, quét PDF và nhận dạng chữ; và Cashew, ghi thu chi không cần mạng.'),
  ogdesc=('Game cao bồi bắt bò và ứng dụng thu chi cho iPhone. Cả hai miễn phí, không cần tài khoản.',
          'Game cao bồi bắt bò, máy quét PDF và ứng dụng thu chi cho iPhone. Tất cả miễn phí, không cần tài khoản.'),
  menu_label='Scanlike',
  menu=[('Trang ứng dụng', 'Quét, tìm và xuất file', 'index'), ('Hỗ trợ', 'Câu hỏi và trợ giúp', 'support'), ('Quyền riêng tư', 'Tài liệu ở trên iPhone', 'privacy')],
  kicker='3 ứng dụng, sắp có trên App Store',
  h1='Game, máy quét và app thu chi cho iPhone',
  lead='Catch the Cow là game cao bồi với 21 loại bò. Scanlike biến giấy tờ thành PDF tìm được theo chữ. Cashew ghi thu chi và ngân sách. Tất cả miễn phí, không cần tài khoản.',
  hero_alt='Thư viện Scanlike tìm từ Harbor, ra một hóa đơn, một hợp đồng thuê và một biên lai',
  h2='Scanlike, quét PDF và nhận dạng chữ',
  sub='Biến hóa đơn, hợp đồng và ghi chú thành PDF tìm được theo chữ. Chữ được đọc ngay trên iPhone, tài liệu không rời khỏi máy.',
  link='Xem trang Scanlike',
  alts=['Màn hình chỉnh trang với bộ lọc, xoay, cắt và xóa',
        'Màn hình Văn bản hiện chữ nhận dạng của một hợp đồng thuê nhà, từng trang',
        'Hợp đồng thuê căn hộ 4 trang với các nút Sửa, Văn bản và Xuất'],
  details_h2=('Giá và thông tin của hai ứng dụng', 'Giá và thông tin của ba ứng dụng'),
  cells=['Quét PDF và nhận dạng chữ', 'Miễn phí, có quảng cáo và watermark nhỏ', 'Scanlike Pro, mua một lần',
         'iPhone', 'Không cần, đọc chữ không cần mạng', 'Tiếng Anh và tiếng Việt'],
  help=['Hỗ trợ', 'Quyền riêng tư', 'Điều khoản'],
  close=('Cả hai ứng dụng sắp có trên iPhone', 'Cả ba ứng dụng sắp có trên iPhone'),
  foot_apps='Ứng dụng', foot_prices='Giá', lang_link='<a href="../index.html" hreflang="en" lang="en">English</a>',
  foot_sl=['Trang ứng dụng', 'Hỗ trợ', 'Quyền riêng tư', 'Điều khoản'],
 ),
}

def must(s, old, new, count=1):
    assert old in s, ('missing', old[:80])
    return s.replace(old, new, count)

def run(path, L):
    s = open(path, encoding='utf-8').read()
    P, SUB = L['P'], L['SUB']
    sl = lambda page: f'{P}scanlike/{SUB}{page}.html'
    for k in ('title', 'details_h2', 'close'):
        s = must(s, L[k][0], L[k][1], -1)
    s = must(s, L['desc'][0], L['desc'][1], -1)
    s = must(s, L['ogdesc'][0], L['ogdesc'][1], -1)

    # nav: a Scanlike column in the menu, a Scanlike word in the bar
    col = '            <div class="menu-col span-3">\n              <p class="t-label">Scanlike</p>\n' + ''.join(
        f'              <a href="{sl(p)}">{a}<span>{b}</span></a>\n' for a, b, p in L['menu']) + '            </div>\n'
    s = must(s, '            <div class="menu-col span-3">\n              <p class="t-label">Cashew</p>', col + '            <div class="menu-col span-3">\n              <p class="t-label">Cashew</p>')
    s = must(s, '      <div class="nav__item"><a class="nav__link" href="#cashew">Cashew</a></div>',
             '      <div class="nav__item"><a class="nav__link" href="#scanlike">Scanlike</a></div>\n      <div class="nav__item"><a class="nav__link" href="#cashew">Cashew</a></div>')

    # hero copy, and Scanlike's library screen in place of the float card
    s = re.sub(r'(<p class="hero__kicker"><span class="dot" aria-hidden="true"></span>)[^<]*', lambda m: m.group(1) + L['kicker'], s)
    s = re.sub(r'(<h1 id="hero-h">)[^<]*', lambda m: m.group(1) + L['h1'], s)
    s = re.sub(r'(<p class="hero__lead">)[^<]*', lambda m: m.group(1) + L['lead'], s)
    s, n = re.subn(r'<div class="ly-float">\s*<div class="ly-float__row">.*?</div>\s*<div class="ly-float__title">.*?</div>\s*</div>',
                   f'<div class="duo__scan"><img src="{P}assets/img/scanlike-02-360.webp" alt="{L["hero_alt"]}" width="360" height="783" data-source="client" data-subject="Scanlike library screen"></div>', s, flags=re.S)
    assert n == 1

    # the Scanlike section, after Cashew's dark band
    figs = ''.join(
        f'        <figure class="frame frame--photo sl-shot span-4{" start-%d" % (i * 4 + 1) if i else ""}"><img class="frame__img" src="{P}assets/img/scanlike-{n}-600.webp" '
        f'srcset="{P}assets/img/scanlike-{n}-360.webp 360w, {P}assets/img/scanlike-{n}-600.webp 600w" sizes="(max-width: 639px) 165px, (max-width: 1023px) 230px, 410px" '
        f'alt="{alt}" width="600" height="1305" loading="lazy" decoding="async"></figure>\n'
        for i, (n, alt) in enumerate(zip(['01', '03', '04'], L['alts'])))
    section = f'''  <section class="section" id="scanlike" aria-labelledby="scanlike-h">
    <div class="wrap">
      <div class="section-head">
        <h2 id="scanlike-h">{L['h2']}</h2>
        <p>{L['sub']}</p>
        <p><a class="link" href="{sl('index')}">{L['link']}</a></p>
      </div>
      <div class="grid sl-shots">
{figs}      </div>
    </div>
  </section>

'''
    s = must(s, '  <section class="section" id="details"', section + '  <section class="section" id="details"')

    # the table: four columns (detail, Catch the Cow, Scanlike, Cashew)
    s = s.replace('<div class="span-4" role="columnheader">', '<div class="span-3" role="columnheader">')
    s = s.replace('<div class="span-4" role="rowheader">', '<div class="span-3" role="rowheader">')
    s = s.replace('span-4 start-5', 'span-3 start-4').replace('span-4 start-9', 'span-3 start-10')
    head = (f'<div class="span-3 start-7" role="columnheader">\n            <div class="cmp__app"><img src="{P}scanlike/assets/icon-256.png" alt="" width="48" height="48" loading="lazy">'
            f'<strong>Scanlike</strong><a class="link" href="{sl("index")}">{L["link"]}</a></div>\n          </div>\n          ')
    help_ = (f'<div class="span-3 start-7 cmp__links" role="cell">' + ''.join(
        f'<a class="link" href="{sl(p)}">{t}</a>' for t, p in zip(L['help'], ['support', 'privacy', 'terms'])) + '</div>\n          ')
    cells = [head] + [f'<div class="span-3 start-7" role="cell">{c}</div>' for c in L['cells']] + [help_]
    rows = iter(cells)
    s, n = re.subn(r'(<div class="grid cmp__row[^"]*" role="row">.*?)(<div class="span-3 start-10)', lambda m: m.group(1) + next(rows) + m.group(2), s, flags=re.S)
    assert n == 8, n

    # footer: the Apps column takes Prices and the language; a Scanlike column joins
    s, n = re.subn(r'<div class="span-2 footer__col"><h4>' + L['foot_apps'] + r'</h4><ul>.*?</ul></div>',
                   f'<div class="span-2 footer__col"><h4>{L["foot_apps"]}</h4><ul><li><a href="#game">Catch the Cow</a></li><li><a href="#scanlike">Scanlike</a></li>'
                   f'<li><a href="#cashew">Cashew</a></li><li><a href="#details">{L["foot_prices"]}</a></li><li>{L["lang_link"]}</li></ul></div>', s, flags=re.S)
    assert n == 1
    s, n = re.subn(r'\s*<div class="span-2 footer__col"><h4>' + L['foot_prices'] + r'</h4><ul>.*?</ul></div>', '', s, flags=re.S)
    assert n == 1
    slcol = (f'<div class="span-2 footer__col"><h4>Scanlike</h4><ul>' + ''.join(
        f'<li><a href="{sl(p)}">{t}</a></li>' for t, p in zip(L['foot_sl'], ['index', 'support', 'privacy', 'terms'])) + '</ul></div>\n        ')
    s = must(s, '<div class="span-2 footer__col"><h4>Cashew</h4>', slcol + '<div class="span-2 footer__col"><h4>Cashew</h4>')
    open(path, 'w', encoding='utf-8').write(s)
    print('ok', path)

run('index.html', T['en'])
run('vi/index.html', T['vi'])
