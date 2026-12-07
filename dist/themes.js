// Compatibility redirects for public entry URLs and old design bookmarks.
(() => {
 const match = location.pathname.match(/^\/design\/(original|studio|editorial|gallery|bold)(\/.*)?$/);
 if (match && match[1] === 'gallery') return;
 const path = match ? (match[2] || '/') : location.pathname;
 location.replace('/design/gallery' + path + location.search + location.hash);
})();
