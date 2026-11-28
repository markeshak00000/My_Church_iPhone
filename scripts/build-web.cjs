const fs = require("node:fs");
const path = require("node:path");
const root = path.resolve(__dirname, "..");
const web = path.join(root, "www");
fs.rmSync(web, { recursive: true, force: true });
fs.mkdirSync(web, { recursive: true });
for (const name of ["index.html", "manifest.webmanifest", "sw.js"]) {
  const source = path.join(root, name);
  if (!fs.existsSync(source)) throw new Error(`Missing required web file: ${name}`);
  fs.copyFileSync(source, path.join(web, name));
}
fs.cpSync(path.join(root, "assets"), path.join(web, "assets"), { recursive: true });
console.log("My Church web build copied to www/");
