/* capture.js -- ChatGPT image-capture helpers (Layer 4: keep big JS OUT of tool-call params).
 *
 * WHY: serialising a ~30-line javascript_tool payload is the high-risk trigger for the
 * "tool call written as text" bug. Inject THIS file ONCE per tab, then every per-image
 * capture is a tiny one-line call instead of a giant inline blob.
 *
 * USAGE (per tab, mainly the ChatGPT tab):
 *   1. inject the contents of this file once -> returns 'cap-installed'
 *   2. per image, only these short calls:
 *        await window.__cap.end()    // scroll to bottom (defeat DOM lazy-load)
 *        await window.__cap.grab()   // re-encode last big img -> PNG -> window.__dlBlob; returns {w,h,size}
 *        window.__cap.btn()          // (re)inject the green top-left CP button
 *      then computer left_click the CP button (trusted gesture) -> writes PNG to clipboard
 *      then save_clip.ps1 -Dest <file.png>
 *   3. dedupe by the returned `size`; Read every saved file to verify content.
 *
 * SELF-GUARD: navigate / reload / crash wipes window.__cap. If `typeof window.__cap` is
 * 'undefined' (or a call throws), just re-inject this file and retry. Re-injection is idempotent.
 */
window.__cap = {
  end: function () {
    window.scrollTo(0, document.body.scrollHeight);
    return { at: 'bottom' };
  },

  grab: async function (min) {
    min = min || 400;
    var imgs = Array.prototype.slice.call(document.images).filter(function (i) { return i.naturalWidth > min; });
    if (!imgs.length) return { e: 'no-img' };
    var im = imgs[imgs.length - 1];
    var bmp = await createImageBitmap(await (await fetch(im.src)).blob());
    var c = document.createElement('canvas');
    c.width = bmp.width; c.height = bmp.height;
    c.getContext('2d').drawImage(bmp, 0, 0);
    var blob = await new Promise(function (r) { c.toBlob(r, 'image/png'); });
    window.__dlBlob = blob;
    return { w: c.width, h: c.height, size: blob.size };
  },

  btn: function () {
    var e = document.getElementById('__cpbtn');
    if (!e) {
      e = document.createElement('button');
      e.id = '__cpbtn';
      e.style.cssText = 'position:fixed;left:8px;top:8px;width:60px;height:40px;z-index:2147483647;background:#0a0;color:#fff;font:16px sans-serif;border:none;cursor:pointer;';
      e.onclick = async function () {
        try {
          await navigator.clipboard.write([new ClipboardItem({ 'image/png': window.__dlBlob })]);
          e.textContent = 'OK';
        } catch (err) {
          e.textContent = 'ERR';
        }
      };
      document.body.appendChild(e);
    }
    e.textContent = 'CP';
    return { btn: 'ready' };
  }
};
'cap-installed';
