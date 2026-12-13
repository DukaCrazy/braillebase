from braillebaseuniversalset import BrailleBaseBniversalSet
from braillebaseoutputstring import BrailleBaseOutputString
from braillebaseio import read_file

class BrailleBase:  
    # map: __letter_brailles[letter: str]  = braille_list} 
    # map: __letter_special_braille_rules_uppercase[letter: str]  = special_braille_list} 


#   self.__letter_brailles: dict[str, list[str]]
#   self.__letter_special_braille_rules_symbol: dict[str, list[str]]
#   self.__letter_special_braille_rules_uppercase: dict[str, list[str]]
#   self.__letter_special_braille_rules_syllabic: dict[str, list[str]]
#   self.__letter_special_braille_rules_RTL: dict[str, list[str]]


#   self.__braille_rules_symbol: str
#   self.__braille_rules_uppercase: str
#   self.__multi_braille_rules_uppercase: str
#   self.__braille_rules_lowcase: str
#   self.__braille_rules_syllabic: str
#   self.__braille_rules_RTL: str

#   self.__BrailleIndex: dict[str, int]

#   self.__BrailleList: list[str]
#   self.__BinaryList: list[list[int]]
#   self.__BinaryStringList: list[str]
#   self.__UnicodeList: list[str]
#   self.__DotCountList: list[int]
#   self.__DotNumberingList: list[list[int]]
#   self.__DotNumberingStringList: list[str]
#   self.__ReverseBrailleList: list[str]


    # collection
    bbDEFAULT = 0
    bbUPPERCASE = 1
    bbSYLLABIC = 2
    bbRTL = 3
    bbSYMBOL = 4

    # output_format
    otBRAILLE = 0
    otINDEX = 1
    otBINARYSTR = 2
    otBINARYLIST = 3
    otUNICODE = 4
    otDOTCOUNT = 5
    otDOTNUMBERINGSTR = 6
    otDOTNUMBERINGLIST = 7
    otFULL = 8
    otREVERSEBRAILLE = 9

    #0000
    def __init__(self):
        """
        0000
        """
        #Tokenize
        self.configure_token(14)

        self.__letter_brailles: dict[str, list[str]] = {}
        #SYMBOL
        self.__letter_special_braille_rules_symbol: dict[str, list[str]] = {}
        self.setting_braille_rules_symbol("")

        #UPPERCASE
        self.__letter_special_braille_rules_uppercase: dict[str, list[str]] = {}
        self.setting_braille_rules_uppercase("⠠", "⠠⠠", "⠠⠄")

        #SYLLABIC
        self.__letter_special_braille_rules_syllabic: dict[str, list[str]] = {}
        self.setting_braille_rules_syllabic("")

        #RTL: Right-to-Left
        self.__letter_special_braille_rules_RTL: dict[str, list[str]] = {}
        self.setting_braille_rules_RTL("")

        #Constructor Initializate
        self.__constructor_all_table()
        self.__constructor_output()
        self.__constructor_map_braille()

        #Output

#---------------------------------------- Registry group (0001) ----------------------------------------
    #-----Append----------------------------------------------------------------------------------------
    #0001-AA
    def append_braille_letter(self, letter: str, braille_list: list, collection = bbDEFAULT):
        """
        Registers a letter and its associated braille list. If the letter already exists, its mapping is overwritten.

        DEFAULT: 0
        UPPERCASE: 1
        SYLLABIC: 2
        RTL: 3
        SYMBOL: 4
        """

        if not isinstance(letter, str):
            raise TypeError("letter must be a string")
        elif len(letter) == 0:
            raise ValueError("letter cannot be empty")
        
        self.__validate_braille_list(braille_list)
        self.__letter_brailles[letter] = braille_list

        match collection:
            case 1:
                self.__letter_special_braille_rules_uppercase[letter] = braille_list
            case 2:
                self.__letter_special_braille_rules_syllabic[letter] = braille_list
            case 3:
                self.__letter_special_braille_rules_RTL[letter] = braille_list
            case 4:
                self.__letter_special_braille_rules_symbol[letter] = braille_list

    #-----Get-------------------------------------------------------------------------------------------
    #0001-B
    def get_brailles_with_letter(self, letter: str):
        """
        This method is the core of the application: it receives a letter* and returns the list of braille symbols associated with it. 
        If the letter* is not registered, an error is raised.
        """
        if letter not in self.__letter_brailles:
            raise KeyError(f"letter '{letter}' not registered")
        

        return self.__letter_brailles[letter]

    #-----Has-------------------------------------------------------------------------------------------
    #0001-CA
    def has_letter(self, letter: str, collection = bbDEFAULT) -> bool:
        """
        Checks whether the given letter is registered in the internal mapping. Returns True or False.

        DEFAULT: 0
        UPPERCASE: 1
        SYLLABIC: 2
        RTL: 3
        SYMBOL: 4
        """
        match collection:
            case 0:
                return letter in self.__letter_brailles
            case 1:
                return letter in self.__letter_special_braille_rules_uppercase
            case 2:
                return letter in self.__letter_special_braille_rules_syllabic
            case 3:
                return letter in self.__letter_special_braille_rules_RTL
            case 4:
                return letter in self.__letter_special_braille_rules_symbol

    #-----Remove----------------------------------------------------------------------------------------
    #0001-D
    def remove_letter(self, letter: str, collection = bbDEFAULT) -> bool:
        """
        Removes the given letter from the internal mapping. Returns True if the letter existed and was removed, otherwise returns False.

        DEFAULT: 0
        UPPERCASE: 1
        SYLLABIC: 2
        RTL: 3
        SYMBOL: 4
        """
        if letter in self.__letter_brailles:
            del self.__letter_brailles[letter]

            match collection:                 
                case 1:
                    if letter in self.__letter_special_braille_rules_uppercase:
                        del  self.__letter_special_braille_rules_uppercase[letter]
                case 2:
                    if letter in self.__letter_special_braille_rules_syllabic:
                        del  self.__letter_special_braille_rules_syllabic[letter]
                case 3:
                    if letter in self.__letter_special_braille_rules_RTL:
                        del  self.__letter_special_braille_rules_RTL[letter]
                case 4:
                    if letter in self.__letter_special_braille_rules_symbol:
                        del  self.__letter_special_braille_rules_symbol[letter]

            return True
        return False

    #-----Get Registered--------------------------------------------------------------------------------
    #0001-EA
    def get_registered_letters(self, collection = bbDEFAULT):
        """
        Returns a list containing all letters currently registered in the internal mapping.

        DEFAULT: 0
        UPPERCASE: 1
        SYLLABIC: 2
        RTL: 3
        SYMBOL: 4
        """
    
        match collection:    
            case 0:
                return list(self.__letter_brailles.keys())             
            case 1:
                return list(self.__letter_special_braille_rules_uppercase.keys())
            case 2:
                return list(self.__letter_special_braille_rules_syllabic.keys())
            case 3:
                return list(self.__letter_special_braille_rules_RTL.keys())
            case 4:
                return list(self.__letter_special_braille_rules_symbol.keys())

    #0001-FA
    def append_multiple_braille_letters(self, letter_braillelist_pattern: list):
        """
        Registers multiple letter-to-braille mappings at once. Each entry is validated and added individually.

        DEFAULT: 0
        UPPERCASE: 1
        SYLLABIC: 2
        RTL: 3
        SYMBOL: 4
        """
        if not isinstance(letter_braillelist_pattern, list):
            raise TypeError("Invalid: append_multiple_braille_letters - #0001-F")

        for index in letter_braillelist_pattern:
            self.append_braille_letter(index[0], index[1], index[2])

    #0001-FB IO Version
    def append_braille_letter_IO(self, target_data_path: str):
        self.append_multiple_braille_letters(read_file(target_data_path))

            
    #0001-G
    def edit_braille_letter(self, letter: str, new_braille_list: list, collection = bbDEFAULT):
        """
        Edits the braille list associated with the given letter. Raises an error if the letter is not registered.

        DEFAULT: 0
        UPPERCASE: 1
        SYLLABIC: 2
        RTL: 3
        SYMBOL: 4
        """
        if letter not in self.__letter_brailles:
            raise KeyError(f"letter '{letter}' not registered")

        self.__validate_braille_list(new_braille_list)
        self.__letter_brailles[letter] = new_braille_list

        match collection:                
            case 1:
                self.__letter_special_braille_rules_uppercase[letter] = new_braille_list
            case 2:
                self.__letter_special_braille_rules_syllabic[letter] = new_braille_list
            case 3:
                self.__letter_special_braille_rules_RTL[letter] = new_braille_list
            case 4:
                self.__letter_special_braille_rules_symbol[letter] = new_braille_list

#---------------------------------------- Mapping group (0003) ----------------------------------------
    #0003-A
    def get_braille_to_index(self, braille: str) -> int:
        """
        Receives a character (string), which must be a valid braille symbol, 
        and returns an integer (int) that represents its position in the Unicode braille table (U+2800 to U+283F).

        '⠀': 0, '⠁': 1, '⠂': 2, '⠃': 3, '⠄': 4, '⠅': 5, '⠆': 6, '⠇': 7,
        '⠈': 8, '⠉': 9, '⠊': 10, '⠋': 11, '⠌': 12, '⠍': 13, '⠎': 14, '⠏': 15,
        '⠐': 16, '⠑': 17, '⠒': 18, '⠓': 19, '⠔': 20, '⠕': 21, '⠖': 22, '⠗': 23,
        '⠘': 24, '⠙': 25, '⠚': 26, '⠛': 27, '⠜': 28, '⠝': 29, '⠞': 30, '⠟': 31,
        '⠠': 32, '⠡': 33, '⠢': 34, '⠣': 35, '⠤': 36, '⠥': 37, '⠦': 38, '⠧': 39,
        '⠨': 40, '⠩': 41, '⠪': 42, '⠫': 43, '⠬': 44, '⠭': 45, '⠮': 46, '⠯': 47,
        '⠰': 48, '⠱': 49, '⠲': 50, '⠳': 51, '⠴': 52, '⠵': 53, '⠶': 54, '⠷': 55,
        '⠸': 56, '⠹': 57, '⠺': 58, '⠻': 59, '⠼': 60, '⠽': 61, '⠾': 62, '⠿': 63
        """

        return self.__BrailleIndex[braille]
  
    #0003-C
    def get_index_to_braille(self, index: int) -> str:
        """
        """
        return self.__BrailleList[index]
    
    #0003-B
    def get_braille_list_to_index_list(self, braille_list: list[str]) -> list[int]:
        """
        Receives multiple characters (strings), each of which must be a valid braille symbol, and returns a list of integers (int), 
        where each value represents the position of the corresponding symbol in the Unicode braille table (U+2800 to U+283F).
         """
        return [self.get_braille_to_index(b) for b in braille_list]
    

#---------------------------------------- Translate Group (0002) ----------------------------------------
   #0002-A
    def convert_text_to_braille_data(self, text: str, output_format = otBRAILLE) -> list:
        """
        Converts text into Braille conversion data.

        The text provided in the first argument is processed through
        the tokenization system. Each token is then converted into a
        list containing the data specified by output_format.

        Available output formats:

        BRAILLE: 0
        INDEX: 1
        BINARY STR: 2
        BINARY LIST: 3
        UNICODE: 4
        DOT COUNT: 5
        DOT NUMBERING STR: 6
        DOT NUMBERING LIST: 7
        FULL DATA: 8
        REVERSE BRAILLE: 9

        Returns:
            list
        """


        tokens = self.core_processing_engine(text)

        result = []

        for iToken in tokens.values():
            brailles = iToken[1]
            result.extend(brailles)

        index_s = self.get_braille_list_to_index_list(result)

        match output_format:
            case 0:
                # Braille
                return result
            
            case 1: #0002-B # translate_text_to_index
                return index_s
            
            case 2: #0002-C # translate_text_to_binary_string
                return [self.__BinaryStringList[i] for i in index_s]
            
            case 3: #0002-D # translate_text_to_binary_list
                return [self.__BinaryList[i] for i in index_s]
            
            case 4: #0002-E # translate_text_to_unicode
                return [self.__UnicodeList[i] for i in index_s]
            
            case 5: #0002-F # translate_text_to_dot_count
                return [self.__DotCountList[i] for i in index_s]
            
            case 6: #0002-G translate_text_to_numbering_string
                return [self.__DotNumberingStringList[i] for i in index_s]
            
            case 7: #0002-H # translate_text_to_numbering_list
                return [self.__DotNumberingList[i] for i in index_s]
            
            case 8: #0002-I # translate_text_to_full_list

                results = []

                for idx in range(len(index_s)):
                    i = index_s[idx]
                    results.append([
                        result[idx],
                        i,
                        self.__BinaryStringList[i],
                        self.__BinaryList[i],
                        self.__UnicodeList[i],
                        self.__DotCountList[i],
                        self.__DotNumberingStringList[i],
                        self.__DotNumberingList[i],
                        self.__ReverseBrailleList[i],
                    ])
                return results
            
            case 9: #0002-J # translate_text_to_reverse_braille
                return [self.__ReverseBrailleList[i] for i in reversed(index_s)]
        return result

    
#---------------------------------------- Output group (0005) ----------------------------------------
        
    #0005-A-0000
    def to_json(self, text: str) -> str:
        """
        """
        return self.__BrailleBaseOutputString.to_data(self.core_processing_engine(text), "A-0000")
    
    #0005-B-0000
    def to_csv(self, text: str) -> str:
        """
        """
        return self.__BrailleBaseOutputString.to_data(self.core_processing_engine(text), "B-0000")

    #0005-C-0000
    def to_xml(self, text: str) -> str:
        """
        """
        return self.__BrailleBaseOutputString.to_data(self.core_processing_engine(text), "C-0000")

    #0005-D-0000
    def to_yaml(self, text: str) -> str:
        """
        """
        return self.__BrailleBaseOutputString.to_data(self.core_processing_engine(text), "D-0000")
    
    #0005-E-0000
    def to_markdown(self, text: str, footer = "Thank you for using Braille Base.") -> str:
        """
        """
        return self.__BrailleBaseOutputString.to_data(self.core_processing_engine(text), "E-0000", self.convert_text_to_braille_data(text), self.convert_text_to_braille_data(text, 9), text, footer)
    
    #0005-F-0000
    #0005-F-0001
    def to_html(self, text: str, footer = "Thank you for using Braille Base.", html_format = 0) -> str:
        """
        """
        match html_format:                
            case 0:     #0005-F-0000
                return self.__BrailleBaseOutputString.to_data(self.core_processing_engine(text), "F-0000", self.convert_text_to_braille_data(text), self.convert_text_to_braille_data(text, 9), text, footer)

            case 1:    #0005-F-0001
                 return self.__BrailleBaseOutputString.to_data(self.core_processing_engine(text), "F-0001", self.convert_text_to_braille_data(text), self.convert_text_to_braille_data(text, 9), text, footer)
                

    #0005-G-0000
    def to_txt(self, text: str, footer = "Thank you for using Braille Base.") -> str:
        """
        """
        return self.__BrailleBaseOutputString.to_data(self.core_processing_engine(text), "G-0000", self.convert_text_to_braille_data(text), self.convert_text_to_braille_data(text, 9), text, footer)

    
    #0005-G-0002
    def to_binary_txt(self, text: str) -> str:
        """
        """
        lines = []

        brailles = self.convert_text_to_braille_data(text)

        for braille_cell in brailles:
            idx = self.__BrailleList.index(braille_cell)                    
            lines.append(self.__BinaryStringList[idx])

        return "\n".join(lines)
 
    #0005-G-0013
    def to_braille_txt(self, text: str) -> str:
        """
        """
        lines = []

        brailles = self.convert_text_to_braille_data(text)

        for braille_cell in brailles:
            idx = self.__BrailleList.index(braille_cell)
            lines.append(self.__BrailleList[idx])

        return "".join(lines)
    
    #0005-G-0023
    def to_reverse_braille_txt(self, text: str) -> str:
        """
        """
        lines = []

        brailles = self.convert_text_to_braille_data(text)

        for braille_cell in reversed(brailles):
            idx = self.__BrailleList.index(braille_cell)
            lines.append(self.__ReverseBrailleList[idx])

        return "".join(lines)

           #----------------------------Internal logic of exceptions-------------------------------
    def __validate_braille_list(self, braille_list: list):
        """
        Internal method that validates a list of braille symbols.  
        Ensures the value is a list, that each item is a string, and that every string is a valid Unicode braille character (U+2800-U+283F).
        """
        if not isinstance(braille_list, list):
            raise TypeError("braille_list must be a list")

        for b in braille_list:
            if not isinstance(b, str):
                raise TypeError("each braille item must be a string")
            if not ("\u2800" <= b <= "\u283F"):
                raise ValueError(f"invalid braille character: {b}")
            
    #----------------------------Internal logic for braille number processing---------------------------
    def prepare_number_braille(self, tokens: list[str]) -> list[str]:
        """
        """
        result = []
        previous = False

        for token in tokens:
            isnum = token.isdigit()

            if isnum and not previous:
                result.append("⠼")

            result.append(token)
            previous = isnum

        return result
    
    #----------------------------Prepare Special 04: symbol   ---------------------------
    def prepare_special_braille_rules_symbol(self, tokens: list[str]) -> list[str]:
        result = []
        previous = False

        for token in tokens:
            is_special = token in self.__letter_special_braille_rules_symbol

            if is_special and not previous:
                result.append(self.__braille_rules_symbol)

            result.append(token)
            previous = is_special

        return result
    
    
    def setting_braille_rules_symbol(self, braille: str):
        self.__braille_rules_symbol = braille

    #----------------------------Prepare Special 01: Roma Letter---------------------------
    def prepare_special_braille_rules_uppercase(self, tokens: list[str]) -> list[str]:
        result = []
        text_size = len(tokens)

        for iLetter in range(text_size):
            previous_letter = tokens[iLetter - 1] if iLetter > 0 else None
            current_letter = tokens[iLetter]
            next_letter = tokens[iLetter + 1] if iLetter < text_size - 1 else None

            has_previous_letter = previous_letter in self.__letter_special_braille_rules_uppercase if previous_letter else False
            has_current_letter = current_letter in self.__letter_special_braille_rules_uppercase
            has_next_letter = next_letter in self.__letter_special_braille_rules_uppercase if next_letter else False

            #2 more Upper
            if not has_previous_letter and has_current_letter and has_next_letter and self.__multi_braille_rules_uppercase != "":
                for iBraille in self.__multi_braille_rules_uppercase:
                    result.append(iBraille)

            #1 Upper
            elif  not has_previous_letter and has_current_letter and not has_next_letter:
                for iBraille in self.__braille_rules_uppercase:
                    result.append(iBraille)

            # Upper, Upper -> Lower
            if has_previous_letter and has_current_letter and not has_next_letter:
                result.append(current_letter)
                for iBraille in self.__braille_rules_lowcase:
                    result.append(iBraille) 
            else:
                result.append(current_letter)

        return result
    
    def setting_braille_rules_uppercase(self, braille_uppercase: str, multi_braille_uppercase: str, braille_lowercase: str):
        """
        Configures the capitalization rules used during Braille conversion.

        Args:
            braille_uppercase (str):
                Indicator applied before a single uppercase letter.
                For example, in the word "Tanaka", only the letter "T"
                requires the single-uppercase indicator.

            multi_braille_uppercase (str):
                Indicator applied at the beginning of a sequence of two or
                more consecutive uppercase letters.
                This value is not combined with `braille_uppercase`.
                If the rule requires multiple Braille characters, the
                complete sequence must be provided in this argument.

            braille_lowercase (str):
                Indicator applied after an uppercase sequence ends,
                signaling a return to lowercase mode.

        Note:
            Any of these indicators may be set to an empty string ("")
            to disable the corresponding rule.
        """
        self.__braille_rules_uppercase = braille_uppercase
        self.__multi_braille_rules_uppercase = multi_braille_uppercase
        self.__braille_rules_lowcase = braille_lowercase

    #----------------------------Prepare Special 02---------------------------
    
    def prepare_special_braille_rules_syllabic(self, tokens: list[str]) -> list[str]:
        result = []
        previous = False

        for token in tokens:
            is_special = token in self.__letter_special_braille_rules_syllabic

            if is_special and not previous:
                result.append(self.__braille_rules_syllabic)

            result.append(token)
            previous = is_special

        return result
    
    def setting_braille_rules_syllabic(self, braille: str):
        self.__braille_rules_syllabic = braille

    #----------------------------Prepare Special 02---------------------------
    
    def prepare_special_braille_rules_RTL(self, tokens: list[str]) -> list[str]:
        result = []
        previous = False

        for token in tokens:
            is_special = token in self.__letter_special_braille_rules_RTL

            if is_special and not previous:
                result.append(self.__braille_rules_RTL)

            result.append(token)
            previous = is_special

        return result
    
    def setting_braille_rules_RTL(self, braille: str):
        self.__braille_rules_RTL = braille

    #----------------------------Token---------------------------
    def configure_token(self, token_size: int):
        """
        Defines the maximum token size analyzed by tokenize_text().

        Higher values allow longer tokens to be recognized, but require
        more checks during tokenization. To use all records from
        BrailleBaseUniversalSet, it is recommended to keep this value
        equal to or greater than the length of the longest registered token.

        Parameters:
            token_size (int): Maximum token size to analyze.
        """
        self._token_size = token_size

    def get_token_size(self) -> int:
        """
        Returns the maximum token size used by tokenize_text().

        This value defines the character limit analyzed during
        tokenization and directly affects methods that depend on
        the token recognition process.

        Returns:
            int
        """
        return self._token_size

    def tokenize_text(self, text: str) -> list[str]:
        """
        Converts a text into a list of registered tokens.

        The method prioritizes the longest possible token at the current
        position in the text. The maximum token size is defined through
        the configure_token() method.

        Returns:
            list[str]
        """

        tokens = []
        i = 0
        max_len = self._token_size  

        while i < len(text):
            matched = False

            for size in range(max_len, 0, -1):
                chunk = text[i:i+size]

                if chunk in self.__letter_brailles:
                    tokens.append(chunk)
                    i += len(chunk)
                    matched = True
                    break

            if not matched:
                raise KeyError(f"letter '{text[i]}' not registered")

        return tokens

#----------------------------Core Processing Engine ---------------------------
    def core_processing_engine(self, text: str) -> dict:
        """
        The Core Processing Engine is responsible for coordinating the processing sequence, 
        delegating each responsibility to its corresponding method.

        Parameters:
        text (str): text (str): The text to be converted.

        Returns:
        dict: A dictionary containing the processed tokens and their corresponding Braille values.
        """
        iToken = 0

        tokens = self.tokenize_text(text)

        tokens = self.prepare_special_braille_rules_symbol(tokens)
        tokens = self.prepare_special_braille_rules_uppercase(tokens)
        tokens = self.prepare_special_braille_rules_syllabic(tokens)
        tokens = self.prepare_special_braille_rules_RTL(tokens)
        tokens = self.prepare_number_braille(tokens)
        
        result = {}
        for token in tokens:
            
            if token == "":
                continue

            brailles = self.get_brailles_with_letter(token)

            result[iToken] = [token, brailles]
            iToken += 1
        return result


        #----------------------------Constructor ---------------------------

    def __constructor_all_table(self):
        from brailletable import BrailleTable

        self.__BrailleList: list[str] = BrailleTable.braille_list() #A
        self.__BinaryList: list[list[int]] = BrailleTable.binary_list() #B
        self.__BinaryStringList: list[str] = BrailleTable.binary_string_list() #C
        self.__UnicodeList: list[str] = BrailleTable.unicode_list() #D
        self.__DotCountList: list[int] = BrailleTable.dot_count() #E
        self.__DotNumberingList: list[list[int]]  = BrailleTable.dot_numbering_list() #F
        self.__DotNumberingStringList: list[str] = BrailleTable.dot_numbering_string_list() #G
        self.__ReverseBrailleList: list[str] = BrailleTable.reverse_braille_list() #H

        self.__BrailleIndex = {
        '⠀': 0, '⠁': 1, '⠂': 2, '⠃': 3, '⠄': 4, '⠅': 5, '⠆': 6, '⠇': 7,
        '⠈': 8, '⠉': 9, '⠊': 10, '⠋': 11, '⠌': 12, '⠍': 13, '⠎': 14, '⠏': 15,
        '⠐': 16, '⠑': 17, '⠒': 18, '⠓': 19, '⠔': 20, '⠕': 21, '⠖': 22, '⠗': 23,
        '⠘': 24, '⠙': 25, '⠚': 26, '⠛': 27, '⠜': 28, '⠝': 29, '⠞': 30, '⠟': 31,
        '⠠': 32, '⠡': 33, '⠢': 34, '⠣': 35, '⠤': 36, '⠥': 37, '⠦': 38, '⠧': 39,
        '⠨': 40, '⠩': 41, '⠪': 42, '⠫': 43, '⠬': 44, '⠭': 45, '⠮': 46, '⠯': 47,
        '⠰': 48, '⠱': 49, '⠲': 50, '⠳': 51, '⠴': 52, '⠵': 53, '⠶': 54, '⠷': 55,
        '⠸': 56, '⠹': 57, '⠺': 58, '⠻': 59, '⠼': 60, '⠽': 61, '⠾': 62, '⠿': 63
    }

    def __constructor_output(self):
        self.__BrailleBaseOutputString = BrailleBaseOutputString(self.__BrailleList, self.__BinaryList, self.__BinaryStringList, self.__UnicodeList, self.__DotCountList, self.__DotNumberingList, self.__DotNumberingStringList, self.__ReverseBrailleList, self.__BrailleIndex)

    def __constructor_map_braille(self):
        self.append_multiple_braille_letters(BrailleBaseBniversalSet.braille_base_universal_set())

