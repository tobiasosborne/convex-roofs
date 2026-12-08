// Print the shared macro table as JSON: node print/macros_dump.mjs  (used by print/tex2md and print/check)
import { MACROS } from './macros.js';
process.stdout.write(JSON.stringify(MACROS, null, 1) + '\n');
