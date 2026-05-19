anime(naruto, accion, largo, divertido, si, no).
anime(onepiece, aventura, largo, divertido, si, no).
anime(deathnote, misterio, corto, serio, no, no).
anime(attackontitan, accion, largo, serio, si, no).
anime(demonslayer, accion, corto, serio, si, no).
anime(jujutsukaisen, accion, corto, divertido, si, no).
anime(clannad, romance, corto, serio, no, si).
anime(toradora, romance, corto, divertido, no, si).
anime(yourlieinapril, romance, corto, serio, no, si).
anime(spyxfamily, aventura, corto, divertido, si, si).
anime(fullmetal, aventura, largo, serio, si, no).
anime(vinlandsaga, aventura, largo, serio, si, no).

recomendar(X, Genero, Duracion, Tono, Peleas, Romance) :-
    anime(X, Genero, Duracion, Tono, Peleas, Romance).