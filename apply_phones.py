#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""대표번호 1551-6431 과 직통 010-5559-2402 를 모든 노출 위치에 함께 배치한다."""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
changed = []

def patch(rel, pairs, expect_once=True):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    orig = s
    for old, new in pairs:
        n = s.count(old)
        if n == 0:
            print(f"[SKIP?] {rel}: pattern not found -> {old[:60]!r}")
            continue
        if expect_once and n > 1:
            print(f"[WARN] {rel}: {n} matches -> {old[:60]!r}")
        s = s.replace(old, new)
    if s != orig:
        p.write_text(s, encoding="utf-8")
        changed.append(rel)

TOP_GUIDE = (
    '      <span>상담 <strong>1551-6431</strong> · 팩스 031-313-2402</span>',
    '      <span class="top-contact">대표 <a href="tel:15516431"><strong>1551-6431</strong></a> · 직통 <a href="tel:01055592402"><strong>010-5559-2402</strong></a><span class="top-fax"> · 팩스 031-313-2402</span></span>',
)
TOP_INDEX = (
    '      <span>상담 <strong>010-5559-2402</strong> · 팩스 031-313-2402</span>',
    TOP_GUIDE[1],
)
HEADER = (
    '      <a href="tel:15516431" class="call-btn-header">\n'
    '        <span>📞 1551-6431</span>\n'
    '      </a>',
    '      <div class="header-calls">\n'
    '        <a href="tel:15516431" class="call-btn-header">\n'
    '          <span>📞 <span class="btn-role">대표 </span>1551-6431</span>\n'
    '        </a>\n'
    '        <a href="tel:01055592402" class="call-btn-header call-btn-mobile">\n'
    '          <span>📱 <span class="btn-role">직통 </span>010-5559-2402</span>\n'
    '        </a>\n'
    '      </div>',
)
FOOTER = (
    '      <div class="footer-call">\n'
    '        <span style="font-size: 13px;">고객상담센터 · 365일</span>\n'
    '        <a href="tel:15516431" class="tel">1551-6431</a>\n'
    '      </div>',
    '      <div class="footer-call">\n'
    '        <span style="font-size: 13px;">고객상담센터 · 365일</span>\n'
    '        <a href="tel:15516431" class="tel">1551-6431</a>\n'
    '        <a href="tel:01055592402" class="tel-sub">직통 010-5559-2402</a>\n'
    '      </div>',
)
CTA_BOX = (
    '        <a href="tel:15516431" class="tel">📞 1551-6431</a>',
    '        <div class="cta-tels">\n'
    '          <a href="tel:15516431" class="tel">📞 1551-6431</a>\n'
    '          <a href="tel:01055592402" class="tel tel-sub">📱 010-5559-2402</a>\n'
    '        </div>',
)
FAB_GUIDE = (
    '    <a href="tel:15516431" class="fab-call" title="전화 상담 1551-6431" aria-label="전화 상담 1551-6431">',
    '    <a href="tel:01055592402" class="fab-call fab-mobile" title="직통 010-5559-2402" aria-label="직통 010-5559-2402 전화">\n'
    '      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18.5h2"/></svg>\n'
    '    </a>\n'
    '    <a href="tel:15516431" class="fab-call" title="전화 상담 1551-6431" aria-label="전화 상담 1551-6431">',
)

# ---------- index.html ----------
patch("index.html", [
    TOP_INDEX,
    HEADER,
    FOOTER,
    (
        '      <div class="hero-actions">\n'
        '        <a href="tel:15516431" class="btn-primary">📞 전화 상담 1551-6431</a>\n'
        '        <a href="https://blog.naver.com/clear_o2" target="_blank" rel="noopener noreferrer" class="btn-secondary">📝 네이버 블로그 바로가기</a>\n'
        '      </div>',
        '      <div class="hero-actions">\n'
        '        <a href="tel:15516431" class="btn-primary">📞 대표 1551-6431</a>\n'
        '        <a href="tel:01055592402" class="btn-primary btn-phone">📱 직통 010-5559-2402</a>\n'
        '        <a href="https://blog.naver.com/clear_o2" target="_blank" rel="noopener noreferrer" class="hero-blog">네이버 블로그에서 더 보기 →</a>\n'
        '      </div>',
    ),
    (
        '        <a href="tel:15516431" class="btn-primary" style="font-size: 19px;">📞 1551-6431</a>\n'
        '        <a href="tel:01055592402" class="btn-secondary">📱 휴대폰 010-5559-2402</a>',
        '        <a href="tel:15516431" class="btn-primary" style="font-size: 19px;">📞 대표 1551-6431</a>\n'
        '        <a href="tel:01055592402" class="btn-secondary">📱 직통 010-5559-2402</a>',
    ),
    (
        '    <a href="tel:15516431" class="fab fab-call" title="전화 상담 1551-6431" aria-label="전화 상담 1551-6431">',
        '    <a href="tel:01055592402" class="fab fab-call fab-mobile" title="직통 010-5559-2402" aria-label="직통 010-5559-2402 전화">\n'
        '      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18.5h2"/></svg>\n'
        '    </a>\n'
        '    <a href="tel:15516431" class="fab fab-call" title="전화 상담 1551-6431" aria-label="전화 상담 1551-6431">',
    ),
    # CSS: 헤더 두 버튼
    (
        '    .call-btn-header {\n'
        '      background: var(--primary);\n'
        '      color: var(--white);\n'
        '      padding: 8px 16px;\n'
        '      border-radius: 999px;\n'
        '      display: flex;\n'
        '      align-items: center;\n'
        '      gap: 8px;\n'
        '      font-weight: 700;\n'
        '      font-size: 15px;\n'
        '    }',
        '    .call-btn-header {\n'
        '      background: var(--primary);\n'
        '      color: var(--white);\n'
        '      padding: 8px 16px;\n'
        '      border-radius: 999px;\n'
        '      display: flex;\n'
        '      align-items: center;\n'
        '      gap: 8px;\n'
        '      font-weight: 700;\n'
        '      font-size: 15px;\n'
        '      white-space: nowrap;\n'
        '    }\n'
        '    .header-calls {\n'
        '      display: flex;\n'
        '      align-items: center;\n'
        '      gap: 8px;\n'
        '    }\n'
        '    .call-btn-header.call-btn-mobile {\n'
        '      background: var(--white);\n'
        '      color: var(--primary);\n'
        '      border: 1.5px solid var(--primary);\n'
        '    }\n'
        '    .top-contact a strong { color: var(--white); }\n'
        '    .top-fax { display: none; }\n'
        '    @media (min-width: 560px) {\n'
        '      .top-fax { display: inline; }\n'
        '    }\n'
        '    @media (max-width: 1140px) {\n'
        '      .btn-role { display: none; }\n'
        '    }\n'
        '    @media (max-width: 639px) {\n'
        '      .header-calls {\n'
        '        flex-direction: column;\n'
        '        align-items: flex-end;\n'
        '        gap: 6px;\n'
        '      }\n'
        '      .call-btn-header {\n'
        '        padding: 5px 11px;\n'
        '        font-size: 12.5px;\n'
        '      }\n'
        '    }',
    ),
    # CSS: 히어로 버튼
    (
        '    .hero-actions {\n'
        '      display: flex;\n'
        '      flex-wrap: wrap;\n'
        '      gap: 12px;\n'
        '      justify-content: center;\n'
        '      margin-top: 8px;\n'
        '    }',
        '    .hero-actions {\n'
        '      display: flex;\n'
        '      flex-wrap: wrap;\n'
        '      gap: 12px;\n'
        '      justify-content: center;\n'
        '      align-items: center;\n'
        '      margin-top: 8px;\n'
        '    }\n'
        '    .btn-phone {\n'
        '      background: rgba(255, 255, 255, 0.16);\n'
        '      border: 1.5px solid rgba(255, 255, 255, 0.65);\n'
        '      color: var(--white);\n'
        '      box-shadow: none;\n'
        '    }\n'
        '    .hero-blog {\n'
        '      font-size: 15px;\n'
        '      color: #d7ecdf;\n'
        '      text-decoration: underline;\n'
        '      text-underline-offset: 4px;\n'
        '      padding: 6px 2px;\n'
        '    }',
    ),
    # CSS: 푸터 + 플로팅
    (
        '    .footer-call .tel {\n'
        '      font-size: 28px;\n'
        '      font-weight: 800;\n'
        '      color: var(--white);\n'
        '      display: block;\n'
        '    }',
        '    .footer-call .tel {\n'
        '      font-size: 28px;\n'
        '      font-weight: 800;\n'
        '      color: var(--white);\n'
        '      display: block;\n'
        '      white-space: nowrap;\n'
        '    }\n'
        '    .footer-call .tel-sub {\n'
        '      display: block;\n'
        '      margin-top: 2px;\n'
        '      font-size: 17px;\n'
        '      font-weight: 700;\n'
        '      color: #cfe8db;\n'
        '      white-space: nowrap;\n'
        '    }',
    ),
    (
        '    .fab-call {\n'
        '      background: var(--primary);\n'
        '      color: var(--white);\n'
        '    }',
        '    .fab-call {\n'
        '      background: var(--primary);\n'
        '      color: var(--white);\n'
        '    }\n'
        '    .fab-mobile {\n'
        '      background: var(--primary-light);\n'
        '    }',
    ),
    # 푸터 하단 여백: 플로팅 버튼 3개가 마지막 문구를 가리지 않도록
    ('      padding: 48px 16px 80px;\n      font-size: 13px;',
     '      padding: 48px 16px 220px;\n      font-size: 13px;'),
])

# ---------- guide pages + privacy ----------
for rel in ["guide/index.html", "guide/copd-oxygen-therapy-insurance.html",
            "guide/winter-oxygen-concentrator-care.html", "privacy.html"]:
    patch(rel, [TOP_GUIDE, HEADER, FOOTER, CTA_BOX, FAB_GUIDE])

# ---------- guide.css ----------
patch("guide/guide.css", [
    (
        '.call-btn-header {\n'
        '  background: var(--primary);\n'
        '  color: var(--white);\n'
        '  padding: 8px 16px;\n'
        '  border-radius: 999px;\n'
        '  display: flex;\n'
        '  align-items: center;\n'
        '  gap: 8px;\n'
        '  font-weight: 700;\n'
        '  font-size: 15px;\n'
        '  white-space: nowrap;\n'
        '}',
        '.call-btn-header {\n'
        '  background: var(--primary);\n'
        '  color: var(--white);\n'
        '  padding: 8px 16px;\n'
        '  border-radius: 999px;\n'
        '  display: flex;\n'
        '  align-items: center;\n'
        '  gap: 8px;\n'
        '  font-weight: 700;\n'
        '  font-size: 15px;\n'
        '  white-space: nowrap;\n'
        '}\n'
        '.header-calls {\n'
        '  display: flex;\n'
        '  align-items: center;\n'
        '  gap: 8px;\n'
        '}\n'
        '.call-btn-header.call-btn-mobile {\n'
        '  background: var(--white);\n'
        '  color: var(--primary);\n'
        '  border: 1.5px solid var(--primary);\n'
        '}\n'
        '.top-contact a strong { color: var(--white); }\n'
        '.top-fax { display: none; }\n'
        '@media (min-width: 560px) {\n'
        '  .top-fax { display: inline; }\n'
        '}\n'
        '@media (max-width: 1140px) {\n'
        '  .btn-role { display: none; }\n'
        '}\n'
        '@media (max-width: 639px) {\n'
        '  .header-calls {\n'
        '    flex-direction: column;\n'
        '    align-items: flex-end;\n'
        '    gap: 6px;\n'
        '  }\n'
        '  .call-btn-header {\n'
        '    padding: 5px 11px;\n'
        '    font-size: 12.5px;\n'
        '  }\n'
        '}',
    ),
    (
        '.cta-box .tel {\n'
        '  display: inline-flex;\n'
        '  align-items: center;\n'
        '  gap: 8px;\n'
        '  background: var(--white);\n'
        '  color: var(--primary);\n'
        '  font-size: 22px;\n'
        '  font-weight: 800;\n'
        '  padding: 12px 26px;\n'
        '  border-radius: 12px;\n'
        '  margin-top: 6px;\n'
        '  white-space: nowrap;\n'
        '}',
        '.cta-tels {\n'
        '  display: flex;\n'
        '  flex-wrap: wrap;\n'
        '  gap: 10px;\n'
        '  justify-content: center;\n'
        '  margin-top: 6px;\n'
        '}\n'
        '.cta-box .tel {\n'
        '  display: inline-flex;\n'
        '  align-items: center;\n'
        '  gap: 8px;\n'
        '  background: var(--white);\n'
        '  color: var(--primary);\n'
        '  font-size: 22px;\n'
        '  font-weight: 800;\n'
        '  padding: 12px 26px;\n'
        '  border-radius: 12px;\n'
        '  margin-top: 0;\n'
        '  white-space: nowrap;\n'
        '}\n'
        '.cta-box .tel.tel-sub {\n'
        '  background: rgba(255, 255, 255, 0.12);\n'
        '  color: var(--white);\n'
        '  border: 1.5px solid rgba(255, 255, 255, 0.55);\n'
        '  font-size: 19px;\n'
        '  padding: 10px 22px;\n'
        '}',
    ),
    (
        '.footer-call .tel {\n'
        '  font-size: 28px;\n'
        '  font-weight: 800;\n'
        '  color: var(--white);\n'
        '  display: block;\n'
        '  white-space: nowrap;\n'
        '}',
        '.footer-call .tel {\n'
        '  font-size: 28px;\n'
        '  font-weight: 800;\n'
        '  color: var(--white);\n'
        '  display: block;\n'
        '  white-space: nowrap;\n'
        '}\n'
        '.footer-call .tel-sub {\n'
        '  display: block;\n'
        '  margin-top: 2px;\n'
        '  font-size: 17px;\n'
        '  font-weight: 700;\n'
        '  color: #cfe8db;\n'
        '  white-space: nowrap;\n'
        '}',
    ),
    (
        '.floating-cta {\n'
        '  position: fixed;\n'
        '  right: 18px;\n'
        '  bottom: calc(20px + env(safe-area-inset-bottom));\n'
        '  z-index: 99;\n'
        '}',
        '.floating-cta {\n'
        '  position: fixed;\n'
        '  right: 18px;\n'
        '  bottom: calc(20px + env(safe-area-inset-bottom));\n'
        '  z-index: 99;\n'
        '  display: flex;\n'
        '  flex-direction: column;\n'
        '  gap: 10px;\n'
        '}',
    ),
    (
        '  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.22);\n'
        '}',
        '  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.22);\n'
        '}\n'
        '.fab-call.fab-mobile {\n'
        '  background: var(--primary-light);\n'
        '}',
    ),
    ('  padding: 48px 16px 80px;\n  font-size: 13px;',
     '  padding: 48px 16px 220px;\n  font-size: 13px;'),
])

print("changed:", changed)
