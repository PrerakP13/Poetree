PYTHON=python

.PHONY: run factorial fascinating_number hello_world maximum_character odd_even docs

run:
	$(PYTHON) main.py Programs/hello_world.poetree

hello_world:
	$(PYTHON) main.py Programs/hello_world.poetree

odd_even:
	$(PYTHON) main.py Programs/odd_even.poetree

factorial:
	$(PYTHON) main.py Programs/factorial.poetree

maximum_character:
	$(PYTHON) main.py Programs/maximum_character.poetree

fascinating_number:
	$(PYTHON) main.py Programs/fascinating_number.poetree

docs:
	doxygen Doxyfile