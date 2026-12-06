# Braille Base (braillebase)
- pypi install braillebase
- version 0.4.0

        Braille Base is an open-source project licensed under the MIT License, designed to offer ease of use for beginners and flexibility for professionals, while prioritizing accuracy, performance, and simplicity in text-to-Braille translation.

In general, official **Braille standards** share the same Braille cells for Roman and Greek alphabet letters, as well as numbers. For this reason, Braille Base uses the **BrailleBaseUniversalSet**, which provides a predefined collection of shared Braille characters across languages.

<ul>
        <li><a href="#RegistryGroup">Registry Group (0001)</a></li>
        <li><ul>
                <li><a href="#GroupIdentification">Group Identification</a></li>
                <li><a href="#RegistryGroupConstants">Registry Group Constants</a></li>
                <li><a href="#RegistryGroupMethodSignature">Registry Group: Method Signature</a></li>
                <li><a href="#append_braille_letter_IO">append_braille_letter_IO()</a></li>
        </ul></li>
        <li><a href="#TranslateGroup">Translate Group (0002)</a></li>
        <li><ul>
                <li><a href="#tokenize_text">Tokenize Text</a></li>
                <li><a href="#setting_braille_rules_uppercase">setting_braille_rules_uppercase()</a></li>
                <li><a href="#CoreProcessingEngine">Core Processing Engine</a></li>
                <li><a href="#TranslateGroupConstants">Translate Group Constants</a></li>
                <li><a href="#convert_text_to_braille_data">convert_text_to_braille_data()</a></li>
        </ul></li>
</ul>

## Registry Group (0001) <span id="RegistryGroup"></span>
<p>Each language has its own rules for Braille transcription. These may include phonetic, syllabic, direct character-to-Braille translation, or other specialized transcription rules.
<br><br>
Therefore, a static character set alone may not be sufficient. API users must also be able to register new characters, edit existing entries, and remove them when necessary.
<br><br>
To support this flexibility, the Braille Base API provides several methods for managing character lists. The following section introduces the methods available in this group.
</p>

### Group Identification <span id="GroupIdentification"></span>
        The methods in this group include an argument called collection, which determines which map the operation will target. Each value corresponds to a specific group, as described below:

<p>
<h4>0 — Default</h4>
The central registry and translation base of Braille Base. All records are stored in this group. The other groups act as auxiliary rule-identification mechanisms, allowing the engine to determine in advance which processing rules should be applied to each character or expression.
<h4>1 — Uppercase</h4>
Used to register uppercase letters, allowing the engine to identify when translation requires the application of an uppercase indicator.
<h4>2 — Syllabic</h4>
Used to register characters and writing systems that follow syllabic rules, such as Hiragana, Jamul, and Pinyin.
<h4>3 — RTL</h4>
Used to register languages whose writing systems follow a right-to-left (RTL) direction.
<h4>4 — Symbol</h4>
Used to register symbols, characters, and special expressions that take priority over all other interpretation rules. It allows complete expressions to be recognized as a single translation unit, preventing their individual characters from being interpreted separately.
</p>

### Registry Group Constants <span id="RegistryGroupConstants"></span>
```python
        bbDEFAULT = 0
        bbUPPERCASE = 1
        bbSYLLABIC = 2
        bbRTL = 3
        bbSYMBOL = 4
```

        As described earlier, registry groups are identified by indices ranging from 0 to 4. However, there is no need to memorize these values. Braille Base exposes predefined constants that map directly to each registry group. For example, use bbUPPERCASE instead of 1.

- In practice, both the numeric identifier and its corresponding constant can be used interchangeably when registering or editing Braille entries. However, using constants is recommended because it improves code readability and makes maintenance easier.

```python
from braillebase import BrailleBase

class BrailleBaseMyLanguage(BrailleBase):
    def __init__(self):

        self.append_braille_letter("CH", ["⠡"], bbUPPERCASE) 
        self.append_braille_letter("SH", ["⠩"], bbUPPERCASE) 
        self.append_braille_letter("TH", ["⠹"], 1) 
        self.append_braille_letter("WH", ["⠱"], 1)
        self.append_braille_letter("あ", ["⠁"],bbSYLLABIC) 
        self.append_braille_letter("い", ["⠃"],bbSYLLABIC) 
        self.append_braille_letter("う", ["⠉"],2) 

        self.edit_braille_letter("え", ["⠋"],bbSYLLABIC)
        self.edit_braille_letter("お", ["⠊"],2)
```

### Registry Group: Method Signature <span id="RegistryGroupMethodSignature"></span>
- The methods in Registry Group (0001) are intuitive and self-explanatory. Nevertheless, the following section provides a brief overview of each method signature.
```python
        Registers a new letter and its Braille representation. Return: None
        def append_braille_letter(self, letter: str, braille_list: list, collection = bbDEFAULT):​‌
```
```python
        Retrieves all Braille cells associated with a letter. Return: list
        def get_brailles_with_letter(self, letter: str):​‌
```
```python
        Checks whether a letter is registered. Return: bool
        def has_letter(self, letter: str, collection = bbDEFAULT) -> bool:​‌
```
```python
        Removes a registered letter. Return: bool (True if removed)
        def remove_letter(self, letter: str, collection = bbDEFAULT) -> bool:​‌
```
```python
        Returns all registered letters from a group. Return: list
        def get_registered_letters(self, collection = bbDEFAULT):​‌
```
```python
        Registers multiple letters at once. Return: None
        def append_multiple_braille_letters(self, letter_braillelist_pattern: list):​‌
```
```python
        Imports letter registrations from a data source. Return: None
        def append_braille_letter_IO(self, target_data_path: str):​‌
```
```python
        Updates the Braille representation of a registered letter. Return: None
        def edit_braille_letter(self, letter: str, new_braille_list: list, collection = bbDEFAULT):
```
### append_braille_letter_IO <span id="append_braille_letter_IO"></span>
- The append_braille_letter_IO method accepts only one argument, which is the path to the file containing the data. The API supports only three data formats: JSON, XML, and CSV.

```json
JSON
[
    {
        "letter": "a",
        "braille": "⠁,⠁",
        "pattern": 0
    },
    {
        "letter": "b",
        "braille": "⠟,⠟,⠟",
        "pattern": 0
    }
]
```

```xml
XML
<?xml version="1.0" encoding="utf-8"?>
<braille_append>
    <item>
        <letter>a</letter>
        <braille>⠁,⠁</braille>
        <pattern>0</pattern>
    </item>

    <item>
        <letter>b</letter>
        <braille>⠟,⠟,⠟</braille>
        <pattern>0</pattern>
    </item>
</braille_append>
```
```csv
CSV
a,"⠁,⠁",0
b,"⠟,⠟,⠟",0
```
- The file data does not contain a header. You must provide the character, the Braille representation, and the group using its numeric identifier, following the format demonstrated in the examples. The group field cannot be omitted, so make sure to specify the correct group for each entry.
- For more information on how to create JSON, XML, or CSV files, please refer directly to the BrailleBaseIO documentation.

## Translate Group (0002) <span id="TranslateGroup"></span>
### Tokenize Text <span id="tokenize_text"></span>
Before using the **Translate Group (0002)**, it is important to understand the conversion rules applied by the system, how text tokenization works, and the relationship between the available *collection*s and output formats.

<p>
<b>Collections function as sets.</b>

self.__letter_brailles: dict[str, list[str]] is the main set.

self.__letter_special_braille_rules_symbol, self.__letter_special_braille_rules_uppercase, self.__letter_special_braille_rules_syllabic, and self.__letter_special_braille_rules_rtl are its subsets.

In other words, all data registered in the subsets is also registered in the main set. For example:
</p>

```
Default {
    Uppercase {},
    Syllabic {},
    RTL {},
    Symbol {},
    other data...
}
```
- Therefore, the main set contains all available entries, while each subset contains only the data related to its respective category.

- The tokenization process is performed through the tokenize_text() method.

- During tokenization, the system always attempts to match the longest registered token at the current position in the text. The maximum token length is defined through the configure_token() method.

- Token recognition is always performed using the main collection (self.__letter_brailles). Because all entries from the special collections are also registered in the main collection, tokenization is not affected by the selected collection. Collections are applied only after token recognition, during the conversion process.

        After tokenization, each token is analyzed individually following a specific sequence of collections.

        The Symbol collection is checked first. Elements belonging to this group do not use special grammatical rules. When a match is found, its value is used directly, without the application of additional indicators.

        Next, the Uppercase collection is analyzed. Unlike the previous group, this collection may require the application of grammatical indicators. The rules vary depending on the configured language. In some languages, the indicator changes according to the number of consecutive uppercase letters; in others, it may also be necessary to apply a lowercase termination indicator after a sequence of uppercase letters.

        The Syllabic and RTL collections are then checked. At present, these groups do not apply special rules during the conversion process. Their primary purpose is to organize entries according to their specific characteristics. However, their existence allows dedicated rules to be implemented in the future without requiring structural changes to the system.

        Finally, the Numeric rule is applied, which is responsible for inserting the numeric indicator whenever required.

        As a result, only the Uppercase and Numeric collections use special indicators during the conversion process, while the remaining collections are primarily intended for data organization and categorization.

- Finally, after all rules and indicators have been applied, the tokens stored in the list are converted into Braille.

- Unlike the previous stages, the conversion process does not apply grammatical rules or special handling. Each token is used directly as a lookup key in the dictionary, returning its corresponding Braille value.

- **Note:** if a key is not registered in the dictionary, an exception will be raised.


### setting_braille_rules_uppercase <span id="setting_braille_rules_uppercase"></span>
```python
    def setting_braille_rules_uppercase(self, braille_uppercase: str, multi_braille_uppercase: str, braille_lowercase: str):
```

- The behavior of the Uppercase collection is fully configurable. The conversion process supports three independent indicators: a single-uppercase indicator, a consecutive-uppercase indicator, and a lowercase indicator.

- The single-uppercase indicator is applied when an isolated uppercase letter is found. For example, in the word "Tanaka", only the letter "T" requires this indicator.

- The consecutive-uppercase indicator is applied at the beginning of a sequence containing two or more uppercase letters. This indicator is independent from the single-uppercase indicator and does not inherit its value. If the rule requires multiple Braille characters, the complete sequence must be provided as part of the configured indicator.

- Some Braille systems also require a lowercase indicator to mark the end of an uppercase sequence and signal a return to lowercase mode. Other systems do not use such an indicator. For this reason, each indicator can be configured independently or disabled by assigning an empty string ("").

### Core Processing Engine <span id="CoreProcessingEngine"></span>

```python
    def core_processing_engine(self, text: str) -> dict:
```

        The Core Processing Engine is responsible for coordinating the processing sequence, 
        delegating each responsibility to its corresponding method.

        Parameters:
        text (str): The text to be converted.

        Returns:
        dict: A dictionary containing the processed tokens and their corresponding Braille values.

<b> Exemple </b>
```python 
bb = BrailleBase()
translate = bb.core_processing_engine("Braille 2026")

print(translate)
```
<b> Output: </b>
```
{0: ['⠠', ['⠠']], 1: ['B', ['⠃']], 2: ['r', ['⠗']], 3: ['a', ['⠁']], 4: ['i', ['⠊']], 5: ['l', ['⠇']], 6: ['l', ['⠇']], 7: ['e', ['⠑']], 8: [' ', ['⠀']], 9: ['⠼', ['⠼']], 10: ['2', ['⠃']], 11: ['0', ['⠚']], 12: ['2', ['⠃']], 13: ['6', ['⠋']]}
```
### Translate Group Constants <span id="TranslateGroupConstants"></span>

```python 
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
```

        Output types are identified by indices ranging from 0 to 9. However, there is no need to memorize these values. Braille Base provides predefined constants that map directly to each output format. For example, use otUNICODE instead of 4.

        These constants are used by the output_format argument to define how Braille data will be returned. Although numeric indices can also be used, constants are recommended because they improve code readability and make maintenance easier.

### def convert_text_to_braille_data <span id="convert_text_to_braille_data"></span>
```python 
    def convert_text_to_braille_data(self, text: str, output_format = otBRAILLE) -> list:
```
- Converts text into Braille conversion data.

- The text provided in the first argument is processed through the tokenization system. Each token is then converted into alist containing the data specified by output_format.

<b> Available output formats:</b>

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

<b> Returns:</b> 
            list

<b> Exemple </b>
```python 
bb = BrailleBase()
translate = bb.convert_text_to_braille_data("Braille 2026", BrailleBase.otDOTNUMBERINGSTR)

print(translate)
```
<b> Output: </b>
```
['6', '1-2', '1-2-3-5', '1', '2-4', '1-2-3', '1-2-3', '1-5', '', '3-4-5-6', '1-2', '2-4-5', '1-2', '1-2-4']
```
