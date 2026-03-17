import time;
import sys;
import os;

import random;

game_title = 'Tik Tak Toe Game';
seperator = '----------------';

players = [
    { # < current player
     'p_char': 0,
     'p_name': 'player 1',
    },
    { # < pc or current player
     'p_char': 0,
     'p_name': 'pc / player 2',
    },
];

turn_of = 0;

menus = {
    'main': {
        'title': game_title,
        'header': '#===============< Main Menu Commands',
        'pvp': 'pvp => player vs player',
        'mvp': 'mvp => machine vs player',
        'mvm': 'mvm => machine vs machine',
        'options': 'options',
        'exit': 'exit',
    },
    'pvp': {
        'title': '#===============< PvP Commands',
        'set': 'set:\r\nset [point] [character] => set a1 x\r\nOR\r\n' +
               '[point] [character] => a1 x',
        'spc': seperator,
        'check': 'check',
        'restart': 'restart',
        'back': 'back',
    },
    'mvp': {
        'title': '#===============< MvP Commands',
        'set': 'set:\r\n[point] => a1',
        'spc': seperator,
        'back': 'back',
    },
    'mvm': {
        'title': '#===============< MvM Commands',
        'back': 'back',
    },
    'options': {
        'title': game_title,
        'title': '#===============< Options Commands',
        'back': 'back',
    }
}

cur_menu = 'main';

grid = {
    'a1': 0, 'a2': 0, 'a3': 0,
    'b1': 0, 'b2': 0, 'b3': 0,
    'c1': 0, 'c2': 0, 'c3': 0,
};

answers = [
    ['a1', 'a2', 'a3'],
    ['b1', 'b2', 'b3'],
    ['c1', 'c2', 'c3'],
    ['a1', 'b2', 'c3'],
    ['a3', 'b2', 'c1'],
    ['a1', 'b1', 'c1'],
    ['a2', 'b2', 'c2'],
    ['a3', 'b3', 'c3']
];

def clear_console():
    os.system('clear');

def draw_menu():
    global cur_menu;

    for key, value in menus[cur_menu].items():
        print(f'{value}');

def draw_board():
    os.system('clear');

    if cur_menu != 'main' and cur_menu != 'options':
        trans_dict = {0: ' ', 1: 'X', -1: 'O'};
        grid_trans = {k: trans_dict[v] for k, v in grid.items()};

        print(f'    1   2   3\r\n\r\n' +
              f'a   {grid_trans['a1']}   {grid_trans['a2']}   {grid_trans['a3']}\r\n\r\n' +
              f'b   {grid_trans['b1']}   {grid_trans['b2']}   {grid_trans['b3']}\r\n\r\n' +
              f'c   {grid_trans['c1']}   {grid_trans['c2']}   {grid_trans['c3']}\r\n');

def restart():
    global grid;

    grid.update({k: 0 for k in grid});

def check():
    for line in answers:
        chars = [grid[p] for p in line];
        if chars[0] != 0 and all(c == chars[0] for c in chars):
            print(f'The winner is {'X' if chars[0] == 1 else 'O'}!');
            restart();

def define_players():
    global players;
    global turn_of;

    players[0]['p_char'], players[1]['p_char'] = random.choice([(1, -1),(-1, 1)]);

    turn_of = 0 if players[0]['p_char'] == 1 else 1;

def next_turn():
    global turn_of;

    swap = {1: 0, 0: 1};

    turn_of = swap[turn_of];

def sub_act_back(ui):
    global cur_menu;

    print('Returning to main menu...');

    cur_menu = 'main';

    restart();

def sub_act_set(ui):
    global cur_menu;
    global players;
    global turn_of;

    parts = ui.strip().split();

    length = len(parts);

    if length > 3:
        return False;

    point = '';
    char = '';

    if length == 3 and parts[0] == 'set':
        point, char = parts[1], parts[2];
    elif length == 2:
        point, char = parts[0], parts[1];
    elif length == 1:
        point = parts[0];

        if len(point) > 2 or len(point) < 2:
            return False;

        if cur_menu == 'mvp' or cur_menu == 'mvm':
            char = players[turn_of]['p_char'];
        else:
            char = 0;

            print(f'Unavalable command!\r\nUse short version or switch mode from pvp!');

    if length > 1:
        if char == 'x' or char == 'o' or char == 'X' or char == 'O':
            if cur_menu == 'pvp':
                char = char.upper();

                char = 1 if char == 'X' else -1;
            else:
                char = 0;

                print(f'Unavalable command!\r\nUse short version or switch mode to pvp!');
        else:
            print(f'Unknown character...\r\nAllowed x and o, also in upper case.');
            return False;

    point = point.lower();

    if point in grid and grid[point] == 0:
        grid[point] = char;

        if cur_menu == 'mvp' or cur_menu == 'mvm':
            next_turn();

        return True;
    else:
        print(f'Unavalable point...');
        return False;

    return False;

def actions():
    global cur_menu;
    global players;
    global seperator;
    global turn_of;

    if cur_menu == 'mvp' or cur_menu == 'mvm':
        print(f'\r\n{seperator}\r\nplayers turn now:\r\n{players[turn_of]['p_name']}\r\n{seperator}');

    if cur_menu != 'pvp' or (cur_menu == 'mvp' and turn_of == 0):
        ui = input('\r\nYour action: ');
    elif cur_menu != 'menu' or cur_menu != 'options':
        print(f'NN moves');

    if ui == '':
        ui = 'None';

    print(f'user input is {ui}');

    #=============================< Handler: Player set func.
    if sub_act_set(ui):
        None;
    #=============================< Main Menu
    elif cur_menu == 'main':
        if ui == 'pvp' or ui == 'mvp' or ui == 'mvm' or ui == 'options':
            print(f'Starting game mode...');

            cur_menu = ui;

            if ui == 'mvp' or ui == 'mvm':
                define_players();

            time.sleep(3);
        elif ui == 'exit':
            print(f'Quiting...');

            return True;
        else:
            print('Error: Unknown command or character!');
    #=============================< PVP
    elif cur_menu == 'pvp':
        if ui == 'check':
            check();
        elif ui == 'restart':
            print(f'Restarting...');

            restart();
            define_players();
        elif ui == 'back':
            sub_act_back(ui);
        else:
            print('Error: Unknown command or character!');
    #=============================< MVP
    elif cur_menu == 'mvp':
        if ui == 'back':
            sub_act_back(ui);
        else:
            print('Error: Unknown command or character!');
    #=============================< MVM
    elif cur_menu == 'mvm':
        if ui == 'back':
            sub_act_back(ui);
        else:
            print('Error: Unknown command or character!');
    #=============================< Options
    elif cur_menu == 'options':
        if ui == 'back':
            sub_act_back(ui);
        else:
            print('Error: Unknown command or character!');
    #=============================< Handler: No options match
    else:
        print('Error: Unknown command or character!');

    return False;

def main():
    print(f'Hello There!');

    while True:
        draw_board();
        draw_menu();
        quit = actions();

        time.sleep(3);

        if quit:
            break;

    clear_console();

if __name__ == '__main__':
     main();
