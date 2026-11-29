// Сборка: dist/ = index.html + static/. Никакого бандлера — пока UI это
// обычные файлы, шаг только раскладывает их в предсказуемый каталог.
import { cp, mkdir, rm } from 'node:fs/promises';

await rm('dist', { recursive: true, force: true });
await mkdir('dist/static', { recursive: true });
await cp('agoralar_ui/index.html', 'dist/index.html');
await cp('agoralar_ui/static', 'dist/static', { recursive: true });
console.log('ui: dist/ готов');
