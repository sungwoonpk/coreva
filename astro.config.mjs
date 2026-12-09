import { defineConfig } from 'astro/config';
import { unified } from '@astrojs/markdown-remark';
import rehypeTableScroll from './src/lib/rehype-table-scroll.ts';
import rehypeTopicNumbers from './src/lib/rehype-topic-numbers.ts';

export default defineConfig({
  markdown: {
    shikiConfig: {
      themes: { light: 'github-light', dark: 'github-dark' },
    },
    // The remark and rehype pipeline stays, so plugins like ours keep working.
    // "1.3 Thinking in Tradeoffs": topic links get their current number.
    // A wide table scrolls inside its own box.
    processor: unified({ rehypePlugins: [rehypeTopicNumbers, rehypeTableScroll] }),
  },
});
