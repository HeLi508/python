# +
# 1 and 2
(
    chickweight
    .sort_values(by='rownum', ascending=False)
)

(
    chickweight
    .sort_values(by='rownum', ignore_index=True)
)

# +
# Bonus
(
    chickweight
    .sort_values(by='rownum', ignore_index=False)
    .iloc[:25]
)

(
    chickweight
    .sort_values(by=['weight', 'chick'], ascending=[True, False])
)
