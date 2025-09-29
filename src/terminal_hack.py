import curses
import locale
import os
import passwordgen
import random
import string
import time

from input_handler import create_input_handler
from sound_handler import SimpleAudioHandler
from terminal_locked import print_centered

os.environ.setdefault('ESCDELAY', '25')  # Set ESCDELAY to 25ms
locale.setlocale(locale.LC_ALL, '')
code = locale.getpreferredencoding()

class Memory:
    def __init__(self, input_handler):
        self.input_handler = input_handler
        self.sound_handler = SimpleAudioHandler()
        self.hardware_handler = None
        self.logged_in = False
        self.locked_out = False
        self.terminal_status = 'Accessible'
        import string_table
        self.string_table = string_table
        self.attempts = 4
        self.likeness = 0
        self.test_result = ''
        self.address = 0
        self.rows = 16
        self.word_length = 5
        self.num_words = 12
        self.selectable_size = 384
        self.side_text_size = 225
        self.max_spacing = 0
        self.word_list = []
        self.word_start_locations = []
        self.side_text = []
        self.selectable_text = []
        self.selection_length = 1
        self.selection_index = 0
        self.highlightable_indices = []
        self.bonus_indices = []
        self.password = ''
        self.word_to_print = ''
        self.key_pressed = 0
        self.offset = 0
        self.cursor_x = 7
        self.cursor_y = 6

        self._drawn_welcome_message = False

        self.init_curses()
        self.make_new_dataset()

    def draw_welcome_message(self, stdscr):
        if not self._drawn_welcome_message:
            self._drawn_welcome_message = True
            delay = 0.02
        else:
            delay = 0.0
        self.draw_rolling_text(stdscr, self.string_table.get_string('welcome_message'), delay)
        time.sleep(delay * 50)

    def init_curses(self):
        self.stdscr = curses.initscr()
        curses.curs_set(False)
        self.stdscr.clear()
        self.stdscr.refresh()
        curses.start_color()
        curses.init_color(9, 1000, 600, 0)
        curses.init_pair(1, 9, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_BLACK, 9)
        self.stdscr.attron(curses.color_pair(1))

    def draw_rolling_text(self, stdscr, text, delay=0.05):
        for char in text:
            stdscr.addch(char)
            stdscr.refresh()
            time.sleep(delay)

    # ... All shared methods (make_new_dataset, update_cursor, get_cursor_pos_from_index, etc.) ...

    def make_new_dataset(self):

        # Choose a new "memory" address to look at
        junk_chars = list(string.punctuation)
        self.address = random.randint(4096, 65500)
        self.selectable_text.clear()
        self.side_text.clear()

        # Test of side text
        for _ in range(self.side_text_size):
            self.side_text.append(' ')

        # Generate a new "memory" dump populated with junk
        for char in range(self.selectable_size):
            self.selectable_text.append(random.choice(junk_chars))

        # Generate a list of words with one password
        self.word_list = passwordgen.get_list_of_words(self.num_words,
                                                       self.word_length)
        random.shuffle(self.word_list)
        self.password = random.choice(self.word_list)
        # Keep track of where the password is for later bonus testing
        # It needs to be randomly placed, but we can't accidentally delete it
        # if a "dud replaced" bonus event occurs
        self.password_location = self.word_list.index(self.password)

        # Randomly insert the words and password among the junk chars,
        # but distribute somewhat evenly to prevent overlap
        self.max_spacing = (self.selectable_size-(self.word_length*self.num_words))//self.num_words
        self.offset = random.randint(1, self.max_spacing)

        for word in self.word_list:
            # Overwrite the junk chars with the words we want
            for char_idx, char in enumerate(list(word)):
                # Place the individual letters
                self.selectable_text[self.offset+char_idx] = word[char_idx]
                # Mark the start of all non-passwords
                if word is not self.word_list[self.password_location] and char_idx == 0:
                    self.word_start_locations.append(self.offset)
            self.offset = self.offset + self.word_length +\
                          random.randint(self.max_spacing-2, self.max_spacing)
            # Keep from placing words too near the end
            if self.offset > self.selectable_size:
                self.offset = self.selectable_size - self.word_length

    def update_cursor(self):

        if self.key_pressed == curses.KEY_DOWN:
            self.cursor_y = self.cursor_y + 1
        elif self.key_pressed == curses.KEY_UP:
            self.cursor_y = self.cursor_y - 1
        elif self.key_pressed == curses.KEY_RIGHT:
            self.cursor_x = self.cursor_x + 1
        elif self.key_pressed == curses.KEY_LEFT:
            self.cursor_x = self.cursor_x - 1

        # Constrain the position to selectable areas of the two columns
        if self.cursor_y < 6:
            self.cursor_y = 21
        elif self.cursor_y > 21:
            self.cursor_y = 6

        if self.cursor_x < 7:
            self.cursor_x = 38
        elif self.cursor_x == 26:  # Did we move left from the column on the right
            self.cursor_x = 18
        elif 18 < self.cursor_x < 27:
            self.cursor_x = 27
        elif self.cursor_x > 38:
            self.cursor_x = 7

        return self.cursor_y, self.cursor_x

    def get_cursor_pos_from_index(self, index):
        # Convert from a spot in selectable_text so
        # we can more easily modify the displayed characters

        self.index = index
        self.x_col = 7
        self.y_row = 6

        self.x_col = self.x_col + (self.index % 12)
        if self.index > 191:
            self.x_col = self.x_col + 20
            self.index = self.index - 192

        self.y_row = self.y_row + (self.index // 12)

        return [self.y_row, self.x_col]

    def get_index_from_cursor_pos(self, cur_y, cur_x):
        # Convert from a displayable cursor location
        # to a spot suitable for iterating through selectable_text

        self.selection_index = 0
        self.x_col = cur_x - 6
        self.y_row = cur_y - 6
        self.selection_characters = []
        self.end_of_word = 0

        if self.x_col > 18:
            self.selection_index = self.selection_index + 191 + (self.x_col - 20)
        else:
            self.selection_index = self.selection_index + self.x_col - 1

        self.selection_index = self.selection_index + (12 * self.y_row)

    def get_indices_of_selection(self):
        # Check for capital letters and open bracket characters
        # Now, look right of a letter in the list until a non letter is found

        self.highlightable_indices.clear()

        if self.selectable_text[self.selection_index].isupper():
            # At most, look right of a letter up to the current word length
            for len_offset, char in enumerate(range(self.word_length+1)):
                # Any junk character marks the end of the word
                if not self.selectable_text[self.selection_index + len_offset].isupper():
                    self.end_of_word = self.selection_index + len_offset
                    self.selection_characters = self.selectable_text[self.end_of_word-self.word_length:
                                                                     self.end_of_word]
                    for idx in range(self.end_of_word-self.word_length, self.end_of_word, 1):
                        self.highlightable_indices.append(idx)
                    break
            return ''.join(self.selection_characters)
        # Or, try and find a matching closing character
        elif self.selectable_text[self.selection_index] in ['(', '{', '[', '<']:
            # I could have iterated over a matching set of closing characters, but this is more readable to me
            if self.selectable_text[self.selection_index] == '(':
                self.closing_char = ')'
            elif self.selectable_text[self.selection_index] == '{':
                self.closing_char = '}'
            elif self.selectable_text[self.selection_index] == '[':
                self.closing_char = ']'
            elif self.selectable_text[self.selection_index] == '<':
                self.closing_char = '>'
            # Columns are 12 chars wide, so search up to that many spaces away within selectable text
            for len_offset, char in enumerate(range(13)):
                # Don't look past the end of the list
                if self.selection_index + len_offset > 383:
                    break
                # Record the indices of the enclosing brackets
                if  self.selectable_text[self.selection_index + len_offset] == self.closing_char:
                    self.end_of_word = self.selection_index + len_offset + 1
                    self.selection_characters = self.selectable_text[self.end_of_word-len_offset-1:
                                                                     self.end_of_word]
                    for idx in range(self.end_of_word-len_offset-1, self.end_of_word, 1):
                        self.highlightable_indices.append(idx)
                    return ''.join(self.selection_characters)
            self.highlightable_indices.append(self.selection_index)
            return self.selectable_text[self.selection_index]
        else: # Neither a letter or set of brackets found
            self.highlightable_indices.append(self.selection_index)
            return self.selectable_text[self.selection_index]
        

    # Replace direct calls to sfx_xxx.play() with self.sound_handler.play('good'), etc.
    # Replace direct input handling with self.input_handler.get_key(self.stdscr)

    def test_selection(self):
        self.likeness = 0
        self.entry_denied = False
        if self.selectable_text[self.highlightable_indices[0]].isupper():
            for char_loc, idx in enumerate(self.highlightable_indices):
                if self.selectable_text[idx] == self.password[char_loc]:
                    self.likeness += 1
            if self.likeness == self.word_length:
                self.logged_in = True
                self.sound_handler.play('good')
                if self.hardware_handler:
                    self.hardware_handler.on_success()
                return self.string_table.get_string('password_accepted')
            else:
                self.entry_denied = True
        elif self.selectable_text[self.highlightable_indices[0]] in ['(', '{', '[', '<'] and \
            len(self.highlightable_indices) > 1 and \
            self.highlightable_indices[0] not in self.bonus_indices:
            self.bonus_indices.append(self.highlightable_indices[0])
            if self.word_start_locations and random.randint(0, 100) > 20:
                self.dud = random.choice(self.word_start_locations)
                self.word_start_locations.remove(self.dud)
                for idx in range(self.word_length):
                    self.selectable_text[self.dud+idx] = '.'
                self.sound_handler.play('dud')
                return self.string_table.get_string('dud_removed')
            else:
                self.attempts = 4
                self.sound_handler.play('reset')
                return self.string_table.get_string('tries_reset')
        elif self.highlightable_indices[0] in self.bonus_indices:
            return ''
        else:
            self.entry_denied = True

        if self.entry_denied:
            self.sound_handler.play('bad')
            if self.attempts > 1:
                self.attempts -= 1
                return self.string_table.get_string('entry_denied')
            else:
                self.locked_out = True
                return self.string_table.get_string('terminal_locked')

    def scroll_side_text(self, text_to_scroll):
        SIDE_PANEL_WIDTH = 25
        SIDE_PANEL_ROWS = 15
        # Ensure side_text is the correct size
        if len(self.side_text) != SIDE_PANEL_WIDTH * SIDE_PANEL_ROWS:
            self.side_text = [' '] * (SIDE_PANEL_WIDTH * SIDE_PANEL_ROWS)

        # Shift all lines up by one (except the last)
        for row in range(SIDE_PANEL_ROWS - 1):
            start = row * SIDE_PANEL_WIDTH
            end = start + SIDE_PANEL_WIDTH
            next_start = (row + 1) * SIDE_PANEL_WIDTH
            next_end = next_start + SIDE_PANEL_WIDTH
            self.side_text[start:end] = self.side_text[next_start:next_end]

        # Write the new string left-aligned, padded to width
        line = '> ' + text_to_scroll
        line = line[:SIDE_PANEL_WIDTH]  # Truncate if too long
        line = line.ljust(SIDE_PANEL_WIDTH)
        self.side_text[-SIDE_PANEL_WIDTH:] = list(line)

    def reset_terminal(self, stdscr):
        self.logged_in = False
        self.locked_out = False
        self.attempts = 4
        self.terminal_status = 'Accessible'
        self._drawn_welcome_message = False
        self.make_new_dataset()
        stdscr.clear()
        self.draw_hack_screen(stdscr)

    def hack(self, stdscr):

        while self.key_pressed not in (ord('q'), 113, 27, curses.KEY_EXIT):
            # Removed stdscr.clear() to minimize flashing
            if not self.locked_out and not self.logged_in:
                self.draw_hack_screen(stdscr)
            elif self.locked_out:
                return "locked_out"
            elif self.logged_in:
                return "logged_in"
            stdscr.refresh()
            self.key_pressed = self.input_handler.get_key(stdscr)
            stdscr.nodelay(False)
        return "exit"

    def print_header(self, stdscr):
        size = stdscr.getmaxyx()
        height, width = size
        stdscr.move(0, 0)
        print_centered(stdscr, self.string_table.get_string('header_1'))

        stdscr.move(1, 0)
        print_centered(stdscr, self.string_table.get_string('header_2'))

        stdscr.move(2, 0)

    def draw_hack_screen(self, stdscr):
        self.update_cursor()
        self.get_index_from_cursor_pos(self.cursor_y, self.cursor_x)
        self.word_to_print = self.get_indices_of_selection()

        # Test Selection, pass, incorrect, bonus, or lockout
        # Also, "scroll" the printed side output up after testing
        if self.key_pressed in (ord('e'), 10, curses.KEY_ENTER):
            self.terminal_status = self.test_selection()
            if self.terminal_status == self.string_table.get_string('entry_denied'):
                self.scroll_side_text(self.word_to_print)
                self.scroll_side_text(self.terminal_status)
                self.scroll_side_text(self.string_table.get_string('likeness') + str(self.likeness))
            elif self.terminal_status == self.string_table.get_string('terminal_locked') or \
                    self.terminal_status == self.string_table.get_string('password_accepted'):
                stdscr.nodelay(True)
            elif self.terminal_status == self.string_table.get_string('tries_reset') or \
                    self.terminal_status == self.string_table.get_string('dud_removed'):
                self.scroll_side_text(self.word_to_print)
                self.scroll_side_text(self.terminal_status)

        # Only draw the welcome message once, not on every redraw
        self.print_header(stdscr)
        #if not self._drawn_welcome_message:
        #    self.draw_welcome_message(stdscr)
        stdscr.addstr(3, 0, self.string_table.get_string('password_required'))
        stdscr.addstr(4,0, self.string_table.get_string('attempts_remaining'))
        # Draw attempts blocks, always overwrite the area
        attempts_str = ''
        for attempt in range(self.attempts):
            attempts_str += ' ' + '\u2588'  # Unicode FULL BLOCK █
        # Pad with spaces to clear previous blocks (max 4 attempts)
        attempts_str = attempts_str.ljust(12)
        stdscr.addstr(4, 20, attempts_str)
        # ...existing code...
        for row in range(self.rows):
            stdscr.addstr(row + 6, 0, hex(self.address+(row * 24)).upper())
            stdscr.addstr(row + 6, 7, ''.join(self.selectable_text[12 * row:(12 * row) + 12]))
            stdscr.addstr(row + 6, 20, hex(self.address+row*24+12).upper())
            stdscr.addstr(row + 6, 27,''.join(self.selectable_text[(12 * row) + 192:(12 * row) + 204]))
        # ...existing code...
        for i, _ in enumerate(self.highlightable_indices):
            self.y_row, self.x_col = self.get_cursor_pos_from_index(self.highlightable_indices[i])
            stdscr.chgat(self.y_row, self.x_col, 1, curses.color_pair(2))
        # ...existing code...
        for row in range(15):
            stdscr.addstr(row + 6, 40, ''.join(self.side_text[25 * row:(25 * row) + 25]))
        # Draw input area, always overwrite with spaces after entry
        max_input_len = 20
        # Only show up to max_input_len - 2 chars (for '> ' prefix)
        visible_word = self.word_to_print[:max_input_len - 2]
        input_str = '> ' + visible_word
        input_str = input_str.ljust(max_input_len)
        stdscr.addstr(21, 40, input_str)
        # Draw a single blinking block just right of the last visible char
        cursor_pos = 42 + len(visible_word)
        stdscr.addch(21, cursor_pos, '\u2588', curses.A_BLINK | curses.color_pair(1))


def run(stdscr) -> str:
    input_handler = create_input_handler()
    memory = Memory(input_handler)

    res = memory.hack(stdscr)
    
    return res

def begin_terminal_hack():
    res = curses.wrapper(run)

    if res == "exit":
        exit(0)
        
    return res