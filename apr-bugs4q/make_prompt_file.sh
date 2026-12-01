for dir_num in 2 3 10 14 30; do
  PROMPT_VERSION="0.0.2"
  DIR_PATH="fix-bugs4q/$dir_num/prompt/$PROMPT_VERSION"
  
  mkdir -p $DIR_PATH

  touch "$DIR_PATH"/prompt_{a,b,c,d}.txt
done