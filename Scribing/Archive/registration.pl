% CS 2510 Introduction to Artificial Intelligence
% Starter code for registration system.

% Note: _ is an anonymous variable. Prolog may bind _,
% but any binding is inaccessible and irrelevant.

% Membership in list. Note: Prolog has built-in member/2.
% Here we write our own just to see how it's done.
% X is a member of list if it is the head of the list (base case).
member(X, [X| _]).
% Recursive case. Deconstruct list as needed.
member(X, [_ | T]) :-
    member(X, T).


% We need to know if the "set" of prerequisites is a "subset" of
% the courses a student has completed. I say "set" and "subset"
% (in quotes) because we'll use lists to represent sets.

% Use lists to represent "sets".
% Complete subset/2 here. You should have a base case and a recursive
% rule that deconstructs a list and checks for membership with member/2
% (above).

% A list is a subset if its head is a member of the other list
% and the tail is also a subset.
% Base case: The empty (prerequisite) list is satisfied by
% any (completion) list.
% >>> Base case (fact) here. <<<

% >>> Recursive case (rule) here. <<<

% Helper to provide a default empty list of completed courses,
% [], if no completed fact for a given student.
completed_list(Student, Completed) :-
    completed(Student, Completed),
    !.  % this is called a "cut" in Prolog. It means "stop right here."
completed_list(Student, []) :-
    student(Student).

prerequisites(cs1210, []).
prerequisites(cs2100, [cs1210]).
% >>> Complete prerequisites here. <<<

% can_register/2
% can_register(Student, Course) is true iff
%   * Student is a student,
%   * Course has prerequisites Prereqs,
%   * Student has completed courses Completed, and
%   * Prereqs is subset (or equal to) of Completed.
%   * Let's say a student cannot re-register for a Course
%     they've already taken. You need a single rule.
% >>> complete can_register/2 here
