.PHONY: interp
interp: interpreter.py
	echo '#!/usr/bin/env python3' > interp
	cat interpreter.py >> interp
	chmod +x interp
