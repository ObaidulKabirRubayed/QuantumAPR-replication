for dir_num in 2 3 10 14 30; do
  PROMPT_VERSION="0.0.2"
  DIR_PATH="fix-bugs4q/$dir_num/prompt"
  

  touch "$DIR_PATH"/prompt_content.txt
  
  cp prompt_template/prompt_content.txt "$DIR_PATH"/prompt_content.txt
done