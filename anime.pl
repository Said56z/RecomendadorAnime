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

% -------------------------------------------------
% REGLAS FLEXIBLES
% -------------------------------------------------

% Coincidencia exacta
recomendar(X, Genero, Duracion, Tono, Peleas, Romance) :-
    anime(X, Genero, Duracion, Tono, Peleas, Romance).

% Coincide genero y tono
recomendar(X, Genero, _, Tono, _, _) :-
    anime(X, Genero, _, Tono, _, _).

% Coincide solo genero
recomendar(X, Genero, _, _, _, _) :-
    anime(X, Genero, _, _, _, _).

% Coincide solo romance
recomendar(X, _, _, _, _, Romance) :-
    anime(X, _, _, _, _, Romance).

% Coincide solo peleas
recomendar(X, _, _, _, Peleas, _) :-
    anime(X, _, _, _, Peleas, _).% -------------------------------------------------
% BASE DE CONOCIMIENTOS (Hechos)
% Formato: anime(Nombre, Genero, Duracion, Tono, Peleas, Romance).
% -------------------------------------------------

% Los que ya tenías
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

% Nuevas combinaciones para evitar resultados vacíos
anime(monster, misterio, largo, serio, no, no).           % Misterio, largo, sin peleas
anime(kaguyasama, romance, corto, divertido, no, si).     % Romance, comedia pura
anime(fruitsbasket, romance, largo, serio, no, si).       % Romance, largo, dramático
anime(onepunchman, accion, corto, divertido, si, no).     % Acción, corto, mucha comedia
anime(cyberpunk, accion, corto, serio, si, si).           % Acción, corto, serio, con romance
anime(haikyuu, deportes, largo, divertido, no, no).       % Deportes, largo (para expandir géneros si gustas)
anime(madeinabyss, aventura, corto, serio, no, no).       % Aventura, corto, oscuro/serio

% -------------------------------------------------
% REGLAS FLEXIBLES (Con cortes de optimización)
% -------------------------------------------------

% 1. Coincidencia exacta (Si encuentra uno aquí, el '!' detiene la búsqueda hacia abajo)
recomendar(X, Genero, Duracion, Tono, Peleas, Romance) :-
    anime(X, Genero, Duracion, Tono, Peleas, Romance), !.

% 2. Coincide género, tono y duración (Filtro fuerte)
recomendar(X, Genero, Duracion, Tono, _, _) :-
    anime(X, Genero, Duracion, Tono, _, _), !.

% 3. Coincide género y tono (Filtro medio)
recomendar(X, Genero, _, Tono, _, _) :-
    anime(X, Genero, _, Tono, _, _), !.

% 4. Coincide solo género (Último recurso por género)
recomendar(X, Genero, _, _, _, _) :-
    anime(X, Genero, _, _, _, _), !.

% 5. Coincide solo por preferencias secundarias (Salvavidas finales)
recomendar(X, _, _, _, _, Romance) :-
    Romance == si, anime(X, _, _, _, _, si), !.

recomendar(X, _, _, _, Peleas, _) :-
    Peleas == si, anime(X, _, _, _, si, _), !.