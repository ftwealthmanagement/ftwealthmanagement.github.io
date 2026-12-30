"""Verify cycle page edits: slogan under pill + chip order + EN mode clean."""
import asyncio, json, re, sys
from playwright.async_api import async_playwright

URL = "file:///C:/Users/donaldzhang/global-macro-review/cycle/index.html"
OUT = "C:/Users/donaldzhang/global-macro-review/tools/_verify_cycle"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1440, "height": 2400})
        await pg.goto(URL)
        await pg.wait_for_timeout(1200)

        # 1) slogan present and positioned under the pill
        slogan = await pg.locator(".tag-line").inner_text()
        slogan_box = await pg.locator(".tag-line").bounding_box()
        pill_box = await pg.locator(".pill.b").first.bounding_box()
        print("slogan:", slogan)
        assert slogan == "会投资，投好资", "slogan text mismatch"
        assert slogan_box["y"] >= pill_box["y"] + pill_box["height"] - 2, "slogan not below pill"

        # 2) chip order
        chips = await pg.locator(".chips[data-group='cat'] .chip").all_inner_texts()
        print("chips:", chips)
        expect = ["全部品类", "个股", "期权", "IPO", "公募基金", "ETF", "美债", "私募基金", "票据", "期货", "数字货币"]
        assert chips == expect, f"chip order mismatch: {chips}"

        # 1b) slogan color is blue (not purple)
        tag_color = await pg.evaluate("getComputedStyle(document.querySelector('.tag-line')).color")
        print("tag-line color:", tag_color)
        assert tag_color == "rgb(37, 99, 235)", f"slogan color not blue: {tag_color}"

        # 2b) crypto row: 2029 tag = 标配, ana text updated, no 右侧信号
        crypto_row = pg.locator("#s2 tr", ).filter(has_text="加密货币")
        tags = await crypto_row.locator(".tag").all_inner_texts()
        print("crypto tags (2027/2028/2029):", tags)
        assert tags == ["低配", "标配", "标配"], f"crypto tags mismatch: {tags}"
        lv = await crypto_row.get_attribute("data-lv")
        assert lv == "un nw nw", f"data-lv mismatch: {lv}"
        ana = await crypto_row.locator(".ana").inner_text()
        print("crypto ana:", ana)
        assert "右侧信号" not in ana, "右侧信号 still present"
        assert "BTC 与 ETH" in ana and "减半周期" in ana and "量子计算" in ana, "ana content missing"

        # 3) default filter still works: click 个股 chip -> only 个股 cards visible
        await pg.locator(".chips[data-group='cat'] .chip[data-v='个股']").click()
        await pg.wait_for_timeout(300)
        vis = []
        for art in await pg.locator("#s3 .pcard").all():
            if await art.is_visible():
                vis.append(await art.get_attribute("data-cat"))
        print("个股 filter shows cats:", set(vis))
        assert set(vis) == {"个股"}, "filter broken after reorder"

        # screenshots ZH
        await pg.locator(".chips[data-group='cat'] .chip.on").first.click()
        await pg.wait_for_timeout(300)
        await pg.screenshot(path=f"{OUT}_zh.png", clip={"x": 0, "y": 0, "width": 1440, "height": 1000})
        await pg.locator(".chips[data-group='cat'] .chip[data-v='个股']").scroll_into_view_if_needed()
        await pg.wait_for_timeout(300)
        s3y = await pg.locator("#s3 .chips").bounding_box()
        await pg.screenshot(path=f"{OUT}_zh_chips.png", clip={"x": 0, "y": s3y["y"] - 60, "width": 1440, "height": 220})

        # 4) EN mode: apply and check zero CJK residue
        await pg.evaluate("setLang('en')")
        await pg.wait_for_timeout(800)
        res = await pg.evaluate("""() => {
            const out = [];
            const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
            let n; while (n = w.nextNode()) {
                const pn = n.parentElement; if (!pn) continue;
                if (pn.closest('script,style')) continue;
                if (/[\\u4e00-\\u9fff]/.test(n.textContent) && n.textContent.trim() && n.textContent.trim() !== '中') out.push(n.textContent.trim().slice(0,40));
            }
            return out;
        }""")
        print("EN CJK residue:", json.dumps(res, ensure_ascii=False))
        assert not res, f"CJK residue in EN mode: {res}"
        slogan_en = await pg.locator(".tag-line").inner_text()
        print("EN slogan:", slogan_en)
        chips_en = await pg.locator(".chips[data-group='cat'] .chip").all_inner_texts()
        print("EN chips:", chips_en)

        await pg.locator(".hero").scroll_into_view_if_needed()
        await pg.wait_for_timeout(300)
        await pg.screenshot(path=f"{OUT}_en.png", clip={"x": 0, "y": 0, "width": 1440, "height": 1000})

        await b.close()
        print("ALL_CHECKS_PASSED")

asyncio.run(main())
