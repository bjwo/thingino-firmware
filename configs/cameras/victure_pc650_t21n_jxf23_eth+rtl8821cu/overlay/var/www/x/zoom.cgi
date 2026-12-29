#!/bin/sh
# shellcheck disable=SC1091  # auth.sh is installed on the camera, not in the build tree
. /var/www/x/auth.sh
require_auth
printf 'Content-Type: application/json\r\nCache-Control: no-store\r\n\r\n'

# T21 has no crop zoom; keep the selector hidden on the PC650.
case "$QUERY_STRING" in
	*info=1*)
		printf '{"status":"ok","supported":false,"factor":1000}\n'
		;;
	*)
		printf '{"status":"error","reason":"zoom not supported"}\n'
		;;
esac
exit 0
