import { Manifest } from '@bitsquare/nopy-cubes';
import { z } from 'zod';

export default Manifest({
  id: 'admin:diagnostics',
  name: 'Diagnostic tools for server administration',
  dependencies: () => [],
  schema: z.object({
    UPDATE: z.boolean().describe('Refresh the apt package index before installing').default(false),
  }),
});
