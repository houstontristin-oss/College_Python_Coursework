hanoi(N) :- move (N, 'A', 'C', 'B')
move(1, From, To, _) :-
    format('Move disk 1 from ~w to ~w', [From, To]).
move(N, From, To, Aux) :-
    % This recursive statement is unknown to me

    N>1
    M is N-1
    move(M, From, Aux, To),
    format('Move disk ~w from ~w to ~w~n', [N, From, To)],
    move(M, Aux, To, From)





