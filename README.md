# Application: ebook diziting
   * This application dizities a book. Each pages of book are scanned and two scripts
     are run to get a well organized directory tree of book where each pages are located at
     an appropriate paths with appropriate name.

# Terminologies
   ## Creating JSON file for book's structure
       * A JSON file is maintained manually which explains the book's hierarchical structure i.e.
         the structure in which the book's topics are arranged.
       * For example following are some structures of common books

         Example A:
            Basics of Chemistry
                Acknowledgement
                Chapter 1
                Chapter 2
                Chapter 3
            Appendix I
            Appendix II

        Example B:
            Electromagnetics
                Preface
                Table of Contents
                Part A
                    Chapter 1
                    Chapter 2
                Part B
                    Chapter 3
                    Chapter 4
                    Chapter 5
                Appendix I
                Appendix II

       * In the above example A and B the books are arranged in their own way. Such structural arranged must
         be explained in a JSON format, explained below, for the program to understand the book's structure.

       * The JSON file, like a program, in this application uses two keywords to explain entire struct-
         ure of a book. Those keywords are "Title" and "Topics" and are case sensitive.

       ### Title:
       * It can be any heading under which either other headings or pages lie. But it can not be a
         simple paragraph's heading under a chapter. Some examples of Title are:-
         Name of a book,
         Acknowledgement,
         Preface,
         Appendix,
         Part 1,
         Part 2,
         Part N,
         Chapter 1,
         Chapter 2,
         Chapter N,
         etc.

       * The Title is converted into a directory when application is executed. So user can choose which heading
         needs its own directory and such headings can be provided in Title.

       * Title is a key whose value is the name of the heading for which a directory gets created on executing
         of application.
       * Example: { "Title" : "Acknowledgement" }

       ### Topics:
       * It is a list of Titles.

       * When a heading (Title) contains so many sub headings then those sub headings are listed in Topics key's
         value. For example in example B, Part 1 is a Title and it contains sub Titles like Chapter 1, Chapter 2
         such sub Titles are put in Topics as list of Titles like below example:
         { "Topics" : [ { "Title" : "Chapter 1" }, { "Title" : "Chater 2" } ] }

       * By using Title and Topics keyword whole book's hierarchical structure can be depicted to the application.

# JSON file for example B above:
    {
        "Title" : "Electromagnetics",
        "Topics" : 
            [
                { "Title" : "Preface" },
                { "Title" : "Table Of Contents" },
                { "Title" : "Part A",
                  "Topics" :
                        [
                            { "Title" : "Chapter 1" },
                            { "Title" : "Chapter 2" }
                        ]
                },
                { "Title" : "Part B",
                  "Topics" :
                        [
                            { "Title" : "Chapter 3" },
                            { "Title" : "Chapter 4" },
                            { "Title" : "Chapter 5" }
                        ]
                },
                { "Title" : "Appendix I" },
                { "Title" : "Appendix II" }
            ] 
    }


# Few rules that must be obeyed while writing JSON for a book:
    * Topics is always a list.

    * Title is always a string.

    * One dictionary , block enclosed between flower braces, can contain only one 'Title'
      and only one 'Topics'. If more 'Title' is there, they must be put in a list in
      'Topics' key's value.

    * Each 'Topics' must be associated with one and only one 'Title' as 'Topics' is simply
      the list of headings inside a parent heading. So 'Topics' can have only one parent.
      But it can have many dictionaries in its value list as a parent can have many child.


# How to run the application:
    * Create appropriate JSON file that exactly explains the hierarchical structure of a
      book. Say it is names sample.json.

    * Then run the command:

        **$python3 create_book_directories.py sample.json**

      It will create a directory tree according to the JSON file which contains all the
      path that resembles the book's hierarchical structure.

    * Now all the images or pdf files of the book's pagegs must be manually pasted at
      the appropriate paths of the directory tree.

    * Note that the name of the images or pdf files must follow following syntax otherwise
      the application may behave unexpectedly.
      syntax: alphabetical-name underscore index dot extension

            **regex pattern for page name: .*?[_][0-9]{1,}[.][a-z]{1,}**

            Examples:       image_10.jpg, page_12.pdf this_is_page_100.txt .
            Since the application's logic is built on underscore, index, dot and extension,
            the name of pages must not contain more than one underscore and dot.

    * Directory name can contain underscore, space, apostrophe but these characters
      should not come twice continuously. The directory name must not contain any
      capital letters or special characters other than underscore, space and apostrophe 
      either.

    * After the pages' images or files are pasted at appropriate location in the 
      directory tree and another script is run to rename those pages appropriately.
      Run the following command to rename files:-

        **$python3 rename_book_pages.py sample.json**

    * After this all the pages are renamed appropriately.
