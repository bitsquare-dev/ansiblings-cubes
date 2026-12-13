import { Manifest } from '@bitsquare/nopy-cubes';
import { z } from 'zod';

/**
 * Manifest for the user:pwdless-sudo cube.
 *
 * Grants one user passwordless sudo, authenticating with the sudo password to
 * do so. Every other cube in this bundle runs its operations with `_sudo=True`
 * and no password, which pyinfra turns into `sudo -n`; on a host whose user is
 * not in a NOPASSWD rule that stops at a password prompt nobody can see. Run
 * this cube once and the rest work as before.
 */
export default Manifest({
  id: 'user:pwdless-sudo',
  name: 'Grant a user passwordless sudo',
  secrets: ['SUDO_PASSWORD'],
  schema: z.object({
    // Empty means the user nopy connects as. That is the account the
    // Raspberry Pi imager created, which is the one that lost NOPASSWD.
    USER: z
      .string()
      .describe('User to grant passwordless sudo (empty for the SSH user)')
      .default(''),
    // No default: there is no placeholder that could stand in for a real
    // password here, and a required key is what makes --use-defaults refuse
    // to run instead of failing inside sudo.
    SUDO_PASSWORD: z
      .string()
      .describe('Sudo password of the SSH user (the account sudo asks for, not USER)'),
  }),
});
