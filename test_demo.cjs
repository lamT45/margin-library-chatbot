const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
class Element {
  constructor() { this.children = []; this.value = ""; }
  append(...items) { this.children.push(...items); }
  focus() {}
}
const nodes = Object.fromEntries(["messages", "input", "prompts", "form"].map(id => [id, new Element()]));
const document = { getElementById: id => nodes[id], createElement: () => new Element() };
const html = fs.readFileSync(path.join(__dirname, "demo.html"), "utf8");
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const context = vm.createContext({ document });
vm.runInContext(script, context);
assert.equal(nodes.prompts.children.length, 5);
nodes.prompts.children[0].onclick();
assert.equal(nodes.messages.children.length, 3);
nodes.input.value = "How do I renew my book?";
nodes.form.onsubmit({ preventDefault() {} });
assert.equal(nodes.messages.children.length, 5);
assert.equal(nodes.input.value, "");
assert.equal(context.predict("How do I renew my book?").label, "renew");
assert.equal(context.predict("Hello").label, "greeting");
console.log("Chatbot interactions passed.");
