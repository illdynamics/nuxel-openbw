PREFIX ?= /usr
ID = dev.nuxel.OpenBWWeb
VER = $(DESTDIR)$(PREFIX)/share/nuxel-openbw/VERSION
BIN = $(DESTDIR)$(PREFIX)/bin/nuxel-openbw
ENTRY = $(DESTDIR)$(PREFIX)/share/applications/$(ID).desktop
ICON = $(DESTDIR)$(PREFIX)/share/icons/hicolor/256x256/apps/$(ID).png

.PHONY: install uninstall check rpm

install:
	install -Dm644 VERSION "$(VER)"
	install -Dm755 src/nuxel-openbw "$(BIN)"
	install -Dm644 data/$(ID).desktop "$(ENTRY)"
	install -Dm644 data/$(ID).png "$(ICON)"

uninstall:
	rm -f "$(VER)" "$(BIN)" "$(ENTRY)" "$(ICON)"

check:
	python3 packaging/rpm/artifact.py check
	desktop-file-validate data/$(ID).desktop
	python3 -B -m unittest discover -v -s tests
	node tests/wasm.js

rpm:
	bash packaging/rpm/build.sh
