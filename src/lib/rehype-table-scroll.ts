// A table with many columns can be wider than a phone. At build time this puts
// every Markdown table in its own box, so the table scrolls sideways there and
// the page does not.
interface Node {
  type: string;
  tagName?: string;
  properties?: Record<string, unknown>;
  children?: Node[];
}

function walk(node: Node) {
  if (!node.children) return;
  node.children = node.children.map((child) => {
    walk(child);
    if (child.type !== 'element' || child.tagName !== 'table') return child;
    return { type: 'element', tagName: 'div', properties: { className: ['table-scroll'] }, children: [child] };
  });
}

export default function rehypeTableScroll() {
  return (tree: Node) => walk(tree);
}
