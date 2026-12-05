student(jane).
student(edwina).
student(oumou).
student(hank).

completed(jane, [cs1210, cs1640, cs2100, cs2240]).
completed(edwina, [cs1210, cs1640, cs2100, cs2240, cs2300, cs2250]).
completed(oumou, [cs1210, cs1640, cs2100, cs2240, cs2300, cs2210]).
completed(hank, []).

% Jane should be able to register for CS 2300, CS 2250, CS 2210, CS 2510, CS 3240, CS 3650.
% Edwina should be able to register for CS 2210, CS 2510, CS 3240, CS 3650.
% Oumou should be able to register for CS 2250, CS 3010, CS 2510, CS 3240, CS 3220, CS 3050, CS 3650.
% Hank is a new first year student and can only register for CS 1210.
