# Map: Automata, non-regularity

## dfa: Finite automata
- Core: A machine with finitely many states can remember only which of finitely many situations it is in.
- Needs: none
- Same idea as: none
- Sources: slides/l3.pdf p. 2-7
- Status: mastered, wins 2, tried {T-2}, due {T+5}

## pumping-lemma: Pumping lemma
- Core: A long word forces a state to repeat, so the loop between the repeats can be run any number of times.
- Needs: dfa
- Same idea as: none
- Sources: slides/l3.pdf p. 10-59; slides/l4.pdf p. 2-49; tutorials/tut2.pdf p. 1-2
- Status: failed, wins 0, tried {T-3}, due {T-1}

## subword-pumping: Subword pumping lemma
- Core: The repeat happens in any long stretch of a word, so we can choose where to pump and protect the rest.
- Needs: pumping-lemma
- Same idea as: none
- Sources: slides/l4.pdf p. 50-81; slides/l5.pdf p. 2-19; tutorials/tut2.pdf p. 2
- Status: failed, wins 0, tried {T-2}, due {T+0}

## jaffe: Jaffe's pumping lemma
- Core: If pumping preserves membership under every continuation, short words stand in for all words, so the language is regular.
- Needs: pumping-lemma
- Same idea as: myhill-nerode (both ask what every continuation can tell apart)
- Sources: slides/l5.pdf p. 20-62; slides/l6.pdf p. 2-81
- Status: failed, wins 0, tried {T-1}, due {T+1}

## minimal-dfa: Minimising a DFA
- Core: States that no continuation can tell apart are the same state.
- Needs: dfa
- Same idea as: myhill-nerode (merging states or words by the same test)
- Sources: slides/l7.pdf p. 5-79; slides/l8.pdf p. 2-32
- Status: passed, wins 1, tried {T-1}, due {T+1}

## myhill-nerode: Myhill-Nerode theorem
- Core: Words that no continuation can tell apart are the states, so a language is regular when it has finitely many such classes.
- Needs: dfa
- Same idea as: minimal-dfa (merging states or words by the same test)
- Sources: slides/l8.pdf p. 38-68; slides/l9.pdf p. 2-64
- Status: failed, wins 0, tried {T-1}, due {T+1}
