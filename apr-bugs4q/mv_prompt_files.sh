for dir_num in 2 3 10 14 30; do
  DIR_PATH="fix-bugs4q/$dir_num"

  mkdir -p $DIR_PATH  

  mv mutate-bugs4q/$dir_num/prompt_{a,b,c}.txt "$DIR_PATH"
done