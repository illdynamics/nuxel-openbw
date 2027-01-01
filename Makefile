PREFIX ?= /usr
ID = dev.nuxel.OpenBWWeb
BIN = $(DESTDIR)$(PREFIX)/bin/nuxel-openbw
ENTRY = $(DESTDIR)$(PREFIX)/share/applications/$(ID).desktop
ICON = $(DESTDIR)$(PREFIX)/share/icons/hicolor/256x256/apps/$(ID).png

.PHONY: install uninstall check rpm

install:
	install -Dm755 src/nuxel-openbw "$(BIN)"
	install -Dm644 data/$(ID).desktop "$(ENTRY)"
	install -Dm644 data/$(ID).png "$(ICON)"

uninstall:
	rm -f "$(BIN)" "$(ENTRY)" "$(ICON)"

check:
	desktop-file-validate data/$(ID).desktop
	python3 -B -m unittest discover -v -s tests
	node tests/wasm.js

rpm:
	bash packaging/rpm/build.sh
