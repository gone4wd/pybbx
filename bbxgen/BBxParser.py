# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,89,606,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,2,29,7,29,1,0,5,0,62,8,0,10,0,12,0,65,9,0,1,
        0,1,0,1,1,3,1,70,8,1,1,1,3,1,73,8,1,1,1,3,1,76,8,1,1,1,1,1,1,2,1,
        2,1,3,1,3,1,3,1,4,1,4,1,4,5,4,88,8,4,10,4,12,4,91,9,4,1,4,3,4,94,
        8,4,1,5,3,5,97,8,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,105,8,5,1,5,1,5,1,
        5,3,5,110,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,131,8,5,1,5,3,5,134,8,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,150,8,5,1,5,1,
        5,3,5,154,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,177,8,5,1,5,1,5,1,5,1,5,1,
        5,1,5,5,5,185,8,5,10,5,12,5,188,9,5,1,5,1,5,1,5,1,5,5,5,194,8,5,
        10,5,12,5,197,9,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,206,8,5,1,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,5,5,217,8,5,10,5,12,5,220,9,5,1,5,
        1,5,3,5,224,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,
        1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,247,8,5,1,5,3,5,250,8,5,
        1,5,1,5,1,5,1,5,1,5,1,5,3,5,258,8,5,1,5,3,5,261,8,5,1,5,1,5,1,5,
        1,5,1,5,1,5,1,5,1,5,1,5,5,5,272,8,5,10,5,12,5,275,9,5,1,5,1,5,1,
        5,1,5,5,5,281,8,5,10,5,12,5,284,9,5,3,5,286,8,5,1,5,1,5,3,5,290,
        8,5,1,5,1,5,1,5,1,5,3,5,296,8,5,3,5,298,8,5,1,5,1,5,1,5,1,5,3,5,
        304,8,5,1,6,1,6,1,6,1,6,1,6,1,6,3,6,312,8,6,1,7,1,7,1,7,1,7,1,7,
        1,7,3,7,320,8,7,1,8,1,8,1,8,5,8,325,8,8,10,8,12,8,328,9,8,1,9,1,
        9,3,9,332,8,9,1,10,1,10,1,11,1,11,1,11,5,11,339,8,11,10,11,12,11,
        342,9,11,1,12,3,12,345,8,12,1,12,1,12,3,12,349,8,12,1,13,1,13,1,
        13,5,13,354,8,13,10,13,12,13,357,9,13,1,14,1,14,1,14,1,14,1,15,1,
        15,1,15,3,15,366,8,15,5,15,368,8,15,10,15,12,15,371,9,15,1,16,1,
        16,1,16,3,16,376,8,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,
        16,1,16,3,16,388,8,16,1,17,1,17,1,17,1,17,1,17,3,17,395,8,17,1,18,
        1,18,1,18,1,18,1,18,3,18,402,8,18,1,18,1,18,1,19,1,19,1,19,5,19,
        409,8,19,10,19,12,19,412,9,19,1,20,1,20,1,20,1,20,1,20,1,20,5,20,
        420,8,20,10,20,12,20,423,9,20,1,20,1,20,3,20,427,8,20,1,20,1,20,
        1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,3,20,440,8,20,1,21,
        1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,3,21,452,8,21,1,22,
        1,22,1,22,1,22,5,22,458,8,22,10,22,12,22,461,9,22,1,22,1,22,1,23,
        1,23,1,23,1,23,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,
        3,24,479,8,24,1,24,1,24,1,24,1,24,3,24,485,8,24,1,25,1,25,1,25,5,
        25,490,8,25,10,25,12,25,493,9,25,1,26,1,26,1,26,3,26,498,8,26,1,
        27,1,27,1,27,1,27,1,27,5,27,505,8,27,10,27,12,27,508,9,27,1,27,1,
        27,1,27,1,27,1,27,3,27,515,8,27,1,27,1,27,3,27,519,8,27,1,27,1,27,
        1,27,1,27,1,27,3,27,526,8,27,1,27,1,27,1,27,1,27,1,27,3,27,533,8,
        27,1,28,1,28,1,28,1,28,3,28,539,8,28,1,28,1,28,1,28,1,28,1,28,1,
        28,1,28,1,28,1,28,1,28,1,28,1,28,1,28,1,28,1,28,5,28,556,8,28,10,
        28,12,28,559,9,28,1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,3,29,569,
        8,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,3,29,578,8,29,1,29,3,29,
        581,8,29,1,29,1,29,1,29,3,29,586,8,29,1,29,1,29,3,29,590,8,29,1,
        29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,3,29,604,
        8,29,1,29,0,1,56,30,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,
        34,36,38,40,42,44,46,48,50,52,54,56,58,0,13,2,0,2,2,37,37,1,0,7,
        8,1,0,22,23,2,0,27,27,34,34,2,0,78,78,85,85,2,0,79,79,81,81,2,0,
        46,46,85,85,2,0,60,60,63,64,1,0,61,62,1,0,63,64,1,0,65,70,1,0,57,
        58,2,0,57,57,85,85,722,0,63,1,0,0,0,2,69,1,0,0,0,4,79,1,0,0,0,6,
        81,1,0,0,0,8,84,1,0,0,0,10,303,1,0,0,0,12,311,1,0,0,0,14,319,1,0,
        0,0,16,321,1,0,0,0,18,331,1,0,0,0,20,333,1,0,0,0,22,335,1,0,0,0,
        24,348,1,0,0,0,26,350,1,0,0,0,28,358,1,0,0,0,30,362,1,0,0,0,32,387,
        1,0,0,0,34,389,1,0,0,0,36,396,1,0,0,0,38,405,1,0,0,0,40,439,1,0,
        0,0,42,451,1,0,0,0,44,453,1,0,0,0,46,464,1,0,0,0,48,484,1,0,0,0,
        50,486,1,0,0,0,52,494,1,0,0,0,54,532,1,0,0,0,56,538,1,0,0,0,58,603,
        1,0,0,0,60,62,3,2,1,0,61,60,1,0,0,0,62,65,1,0,0,0,63,61,1,0,0,0,
        63,64,1,0,0,0,64,66,1,0,0,0,65,63,1,0,0,0,66,67,5,0,0,1,67,1,1,0,
        0,0,68,70,3,4,2,0,69,68,1,0,0,0,69,70,1,0,0,0,70,72,1,0,0,0,71,73,
        3,6,3,0,72,71,1,0,0,0,72,73,1,0,0,0,73,75,1,0,0,0,74,76,3,8,4,0,
        75,74,1,0,0,0,75,76,1,0,0,0,76,77,1,0,0,0,77,78,5,88,0,0,78,3,1,
        0,0,0,79,80,5,78,0,0,80,5,1,0,0,0,81,82,5,85,0,0,82,83,5,77,0,0,
        83,7,1,0,0,0,84,89,3,10,5,0,85,86,5,76,0,0,86,88,3,10,5,0,87,85,
        1,0,0,0,88,91,1,0,0,0,89,87,1,0,0,0,89,90,1,0,0,0,90,93,1,0,0,0,
        91,89,1,0,0,0,92,94,5,76,0,0,93,92,1,0,0,0,93,94,1,0,0,0,94,9,1,
        0,0,0,95,97,5,1,0,0,96,95,1,0,0,0,96,97,1,0,0,0,97,98,1,0,0,0,98,
        99,3,48,24,0,99,100,5,70,0,0,100,101,3,56,28,0,101,304,1,0,0,0,102,
        104,7,0,0,0,103,105,3,30,15,0,104,103,1,0,0,0,104,105,1,0,0,0,105,
        304,1,0,0,0,106,107,7,0,0,0,107,109,3,44,22,0,108,110,3,30,15,0,
        109,108,1,0,0,0,109,110,1,0,0,0,110,304,1,0,0,0,111,112,7,0,0,0,
        112,113,5,39,0,0,113,114,3,44,22,0,114,115,3,56,28,0,115,304,1,0,
        0,0,116,117,5,3,0,0,117,304,3,38,19,0,118,119,5,3,0,0,119,120,3,
        44,22,0,120,121,3,38,19,0,121,304,1,0,0,0,122,123,5,31,0,0,123,304,
        3,30,15,0,124,125,5,4,0,0,125,126,3,56,28,0,126,127,5,5,0,0,127,
        130,3,8,4,0,128,129,5,6,0,0,129,131,3,8,4,0,130,128,1,0,0,0,130,
        131,1,0,0,0,131,133,1,0,0,0,132,134,5,8,0,0,133,132,1,0,0,0,133,
        134,1,0,0,0,134,304,1,0,0,0,135,136,5,4,0,0,136,137,3,56,28,0,137,
        138,5,5,0,0,138,304,1,0,0,0,139,304,5,6,0,0,140,304,7,1,0,0,141,
        142,5,9,0,0,142,143,5,85,0,0,143,144,5,70,0,0,144,145,3,56,28,0,
        145,146,5,10,0,0,146,149,3,56,28,0,147,148,5,11,0,0,148,150,3,56,
        28,0,149,147,1,0,0,0,149,150,1,0,0,0,150,304,1,0,0,0,151,153,5,12,
        0,0,152,154,5,85,0,0,153,152,1,0,0,0,153,154,1,0,0,0,154,304,1,0,
        0,0,155,156,5,13,0,0,156,304,3,56,28,0,157,304,5,14,0,0,158,304,
        5,15,0,0,159,160,5,16,0,0,160,304,3,56,28,0,161,162,5,17,0,0,162,
        304,3,56,28,0,163,164,5,18,0,0,164,304,5,19,0,0,165,166,5,18,0,0,
        166,304,3,56,28,0,167,304,5,19,0,0,168,304,5,20,0,0,169,304,5,21,
        0,0,170,171,5,22,0,0,171,304,3,20,10,0,172,173,5,23,0,0,173,304,
        3,20,10,0,174,176,5,24,0,0,175,177,3,56,28,0,176,175,1,0,0,0,176,
        177,1,0,0,0,177,304,1,0,0,0,178,179,5,25,0,0,179,180,3,56,28,0,180,
        181,7,2,0,0,181,186,3,20,10,0,182,183,5,75,0,0,183,185,3,20,10,0,
        184,182,1,0,0,0,185,188,1,0,0,0,186,184,1,0,0,0,186,187,1,0,0,0,
        187,304,1,0,0,0,188,186,1,0,0,0,189,190,5,26,0,0,190,195,3,54,27,
        0,191,192,5,75,0,0,192,194,3,54,27,0,193,191,1,0,0,0,194,197,1,0,
        0,0,195,193,1,0,0,0,195,196,1,0,0,0,196,304,1,0,0,0,197,195,1,0,
        0,0,198,199,7,3,0,0,199,304,3,38,19,0,200,201,5,30,0,0,201,304,3,
        20,10,0,202,203,5,27,0,0,203,205,3,44,22,0,204,206,3,38,19,0,205,
        204,1,0,0,0,205,206,1,0,0,0,206,304,1,0,0,0,207,208,5,27,0,0,208,
        209,5,39,0,0,209,210,3,44,22,0,210,211,3,48,24,0,211,304,1,0,0,0,
        212,213,5,28,0,0,213,218,3,24,12,0,214,215,5,75,0,0,215,217,3,24,
        12,0,216,214,1,0,0,0,217,220,1,0,0,0,218,216,1,0,0,0,218,219,1,0,
        0,0,219,304,1,0,0,0,220,218,1,0,0,0,221,223,5,29,0,0,222,224,3,20,
        10,0,223,222,1,0,0,0,223,224,1,0,0,0,224,304,1,0,0,0,225,226,5,35,
        0,0,226,227,3,44,22,0,227,228,3,56,28,0,228,304,1,0,0,0,229,230,
        5,55,0,0,230,304,3,16,8,0,231,232,5,56,0,0,232,304,3,16,8,0,233,
        234,5,36,0,0,234,304,3,44,22,0,235,236,5,38,0,0,236,304,3,44,22,
        0,237,238,5,40,0,0,238,304,3,20,10,0,239,304,5,41,0,0,240,241,5,
        42,0,0,241,304,3,56,28,0,242,243,5,43,0,0,243,249,5,84,0,0,244,246,
        5,71,0,0,245,247,3,22,11,0,246,245,1,0,0,0,246,247,1,0,0,0,247,248,
        1,0,0,0,248,250,5,72,0,0,249,244,1,0,0,0,249,250,1,0,0,0,250,251,
        1,0,0,0,251,252,5,70,0,0,252,304,3,56,28,0,253,254,5,43,0,0,254,
        260,5,84,0,0,255,257,5,71,0,0,256,258,3,22,11,0,257,256,1,0,0,0,
        257,258,1,0,0,0,258,259,1,0,0,0,259,261,5,72,0,0,260,255,1,0,0,0,
        260,261,1,0,0,0,261,304,1,0,0,0,262,304,5,44,0,0,263,264,5,45,0,
        0,264,304,3,56,28,0,265,304,5,46,0,0,266,304,5,47,0,0,267,268,5,
        48,0,0,268,273,3,56,28,0,269,270,5,75,0,0,270,272,3,12,6,0,271,269,
        1,0,0,0,272,275,1,0,0,0,273,271,1,0,0,0,273,274,1,0,0,0,274,304,
        1,0,0,0,275,273,1,0,0,0,276,285,5,49,0,0,277,282,3,14,7,0,278,279,
        5,75,0,0,279,281,3,14,7,0,280,278,1,0,0,0,281,284,1,0,0,0,282,280,
        1,0,0,0,282,283,1,0,0,0,283,286,1,0,0,0,284,282,1,0,0,0,285,277,
        1,0,0,0,285,286,1,0,0,0,286,304,1,0,0,0,287,289,5,50,0,0,288,290,
        3,56,28,0,289,288,1,0,0,0,289,290,1,0,0,0,290,304,1,0,0,0,291,297,
        5,51,0,0,292,295,3,56,28,0,293,294,5,75,0,0,294,296,3,46,23,0,295,
        293,1,0,0,0,295,296,1,0,0,0,296,298,1,0,0,0,297,292,1,0,0,0,297,
        298,1,0,0,0,298,304,1,0,0,0,299,304,5,52,0,0,300,304,5,53,0,0,301,
        302,5,54,0,0,302,304,3,56,28,0,303,96,1,0,0,0,303,102,1,0,0,0,303,
        106,1,0,0,0,303,111,1,0,0,0,303,116,1,0,0,0,303,118,1,0,0,0,303,
        122,1,0,0,0,303,124,1,0,0,0,303,135,1,0,0,0,303,139,1,0,0,0,303,
        140,1,0,0,0,303,141,1,0,0,0,303,151,1,0,0,0,303,155,1,0,0,0,303,
        157,1,0,0,0,303,158,1,0,0,0,303,159,1,0,0,0,303,161,1,0,0,0,303,
        163,1,0,0,0,303,165,1,0,0,0,303,167,1,0,0,0,303,168,1,0,0,0,303,
        169,1,0,0,0,303,170,1,0,0,0,303,172,1,0,0,0,303,174,1,0,0,0,303,
        178,1,0,0,0,303,189,1,0,0,0,303,198,1,0,0,0,303,200,1,0,0,0,303,
        202,1,0,0,0,303,207,1,0,0,0,303,212,1,0,0,0,303,221,1,0,0,0,303,
        225,1,0,0,0,303,229,1,0,0,0,303,231,1,0,0,0,303,233,1,0,0,0,303,
        235,1,0,0,0,303,237,1,0,0,0,303,239,1,0,0,0,303,240,1,0,0,0,303,
        242,1,0,0,0,303,253,1,0,0,0,303,262,1,0,0,0,303,263,1,0,0,0,303,
        265,1,0,0,0,303,266,1,0,0,0,303,267,1,0,0,0,303,276,1,0,0,0,303,
        287,1,0,0,0,303,291,1,0,0,0,303,299,1,0,0,0,303,300,1,0,0,0,303,
        301,1,0,0,0,304,11,1,0,0,0,305,306,5,85,0,0,306,307,5,73,0,0,307,
        308,5,33,0,0,308,312,5,74,0,0,309,312,3,46,23,0,310,312,3,56,28,
        0,311,305,1,0,0,0,311,309,1,0,0,0,311,310,1,0,0,0,312,13,1,0,0,0,
        313,314,5,85,0,0,314,315,5,73,0,0,315,316,5,33,0,0,316,320,5,74,
        0,0,317,320,3,46,23,0,318,320,5,85,0,0,319,313,1,0,0,0,319,317,1,
        0,0,0,319,318,1,0,0,0,320,15,1,0,0,0,321,326,3,56,28,0,322,323,5,
        75,0,0,323,325,3,18,9,0,324,322,1,0,0,0,325,328,1,0,0,0,326,324,
        1,0,0,0,326,327,1,0,0,0,327,17,1,0,0,0,328,326,1,0,0,0,329,332,3,
        46,23,0,330,332,3,56,28,0,331,329,1,0,0,0,331,330,1,0,0,0,332,19,
        1,0,0,0,333,334,7,4,0,0,334,21,1,0,0,0,335,340,5,85,0,0,336,337,
        5,75,0,0,337,339,5,85,0,0,338,336,1,0,0,0,339,342,1,0,0,0,340,338,
        1,0,0,0,340,341,1,0,0,0,341,23,1,0,0,0,342,340,1,0,0,0,343,345,5,
        64,0,0,344,343,1,0,0,0,344,345,1,0,0,0,345,346,1,0,0,0,346,349,5,
        78,0,0,347,349,5,79,0,0,348,344,1,0,0,0,348,347,1,0,0,0,349,25,1,
        0,0,0,350,355,3,56,28,0,351,352,5,75,0,0,352,354,3,56,28,0,353,351,
        1,0,0,0,354,357,1,0,0,0,355,353,1,0,0,0,355,356,1,0,0,0,356,27,1,
        0,0,0,357,355,1,0,0,0,358,359,5,46,0,0,359,360,5,70,0,0,360,361,
        3,56,28,0,361,29,1,0,0,0,362,369,3,32,16,0,363,365,5,75,0,0,364,
        366,3,32,16,0,365,364,1,0,0,0,365,366,1,0,0,0,366,368,1,0,0,0,367,
        363,1,0,0,0,368,371,1,0,0,0,369,367,1,0,0,0,369,370,1,0,0,0,370,
        31,1,0,0,0,371,369,1,0,0,0,372,375,3,56,28,0,373,374,5,77,0,0,374,
        376,3,56,28,0,375,373,1,0,0,0,375,376,1,0,0,0,376,388,1,0,0,0,377,
        388,3,34,17,0,378,388,3,36,18,0,379,380,5,85,0,0,380,381,5,73,0,
        0,381,382,5,33,0,0,382,388,5,74,0,0,383,388,5,61,0,0,384,385,5,32,
        0,0,385,386,5,70,0,0,386,388,3,20,10,0,387,372,1,0,0,0,387,377,1,
        0,0,0,387,378,1,0,0,0,387,379,1,0,0,0,387,383,1,0,0,0,387,384,1,
        0,0,0,388,33,1,0,0,0,389,394,5,80,0,0,390,391,5,71,0,0,391,392,3,
        26,13,0,392,393,5,72,0,0,393,395,1,0,0,0,394,390,1,0,0,0,394,395,
        1,0,0,0,395,35,1,0,0,0,396,397,5,82,0,0,397,398,5,71,0,0,398,401,
        3,56,28,0,399,400,5,75,0,0,400,402,3,56,28,0,401,399,1,0,0,0,401,
        402,1,0,0,0,402,403,1,0,0,0,403,404,5,72,0,0,404,37,1,0,0,0,405,
        410,3,40,20,0,406,407,5,75,0,0,407,409,3,40,20,0,408,406,1,0,0,0,
        409,412,1,0,0,0,410,408,1,0,0,0,410,411,1,0,0,0,411,39,1,0,0,0,412,
        410,1,0,0,0,413,426,3,48,24,0,414,415,5,77,0,0,415,416,5,71,0,0,
        416,421,3,42,21,0,417,418,5,75,0,0,418,420,3,42,21,0,419,417,1,0,
        0,0,420,423,1,0,0,0,421,419,1,0,0,0,421,422,1,0,0,0,422,424,1,0,
        0,0,423,421,1,0,0,0,424,425,5,72,0,0,425,427,1,0,0,0,426,414,1,0,
        0,0,426,427,1,0,0,0,427,440,1,0,0,0,428,429,5,85,0,0,429,430,5,73,
        0,0,430,431,5,33,0,0,431,440,5,74,0,0,432,440,5,61,0,0,433,434,5,
        32,0,0,434,435,5,70,0,0,435,440,3,20,10,0,436,440,3,34,17,0,437,
        440,3,36,18,0,438,440,5,79,0,0,439,413,1,0,0,0,439,428,1,0,0,0,439,
        432,1,0,0,0,439,433,1,0,0,0,439,436,1,0,0,0,439,437,1,0,0,0,439,
        438,1,0,0,0,440,41,1,0,0,0,441,442,7,5,0,0,442,443,5,70,0,0,443,
        452,3,20,10,0,444,445,5,85,0,0,445,446,5,70,0,0,446,447,3,56,28,
        0,447,448,5,75,0,0,448,449,3,56,28,0,449,452,1,0,0,0,450,452,3,56,
        28,0,451,441,1,0,0,0,451,444,1,0,0,0,451,450,1,0,0,0,452,43,1,0,
        0,0,453,454,5,71,0,0,454,459,3,56,28,0,455,456,5,75,0,0,456,458,
        3,46,23,0,457,455,1,0,0,0,458,461,1,0,0,0,459,457,1,0,0,0,459,460,
        1,0,0,0,460,462,1,0,0,0,461,459,1,0,0,0,462,463,5,72,0,0,463,45,
        1,0,0,0,464,465,7,6,0,0,465,466,5,70,0,0,466,467,3,56,28,0,467,47,
        1,0,0,0,468,469,5,85,0,0,469,470,5,73,0,0,470,471,3,26,13,0,471,
        472,5,74,0,0,472,485,1,0,0,0,473,474,5,85,0,0,474,475,5,71,0,0,475,
        478,3,56,28,0,476,477,5,75,0,0,477,479,3,56,28,0,478,476,1,0,0,0,
        478,479,1,0,0,0,479,480,1,0,0,0,480,481,5,72,0,0,481,485,1,0,0,0,
        482,485,5,83,0,0,483,485,5,85,0,0,484,468,1,0,0,0,484,473,1,0,0,
        0,484,482,1,0,0,0,484,483,1,0,0,0,485,49,1,0,0,0,486,491,3,48,24,
        0,487,488,5,75,0,0,488,490,3,48,24,0,489,487,1,0,0,0,490,493,1,0,
        0,0,491,489,1,0,0,0,491,492,1,0,0,0,492,51,1,0,0,0,493,491,1,0,0,
        0,494,497,3,56,28,0,495,496,5,77,0,0,496,498,3,56,28,0,497,495,1,
        0,0,0,497,498,1,0,0,0,498,53,1,0,0,0,499,500,5,85,0,0,500,501,5,
        73,0,0,501,506,3,52,26,0,502,503,5,75,0,0,503,505,3,52,26,0,504,
        502,1,0,0,0,505,508,1,0,0,0,506,504,1,0,0,0,506,507,1,0,0,0,507,
        509,1,0,0,0,508,506,1,0,0,0,509,518,5,74,0,0,510,511,5,71,0,0,511,
        514,3,56,28,0,512,513,5,75,0,0,513,515,3,56,28,0,514,512,1,0,0,0,
        514,515,1,0,0,0,515,516,1,0,0,0,516,517,5,72,0,0,517,519,1,0,0,0,
        518,510,1,0,0,0,518,519,1,0,0,0,519,533,1,0,0,0,520,521,5,85,0,0,
        521,522,5,71,0,0,522,525,3,56,28,0,523,524,5,75,0,0,524,526,3,56,
        28,0,525,523,1,0,0,0,525,526,1,0,0,0,526,527,1,0,0,0,527,528,5,72,
        0,0,528,533,1,0,0,0,529,530,5,85,0,0,530,531,5,77,0,0,531,533,3,
        56,28,0,532,499,1,0,0,0,532,520,1,0,0,0,532,529,1,0,0,0,533,55,1,
        0,0,0,534,535,6,28,-1,0,535,536,7,7,0,0,536,539,3,56,28,7,537,539,
        3,58,29,0,538,534,1,0,0,0,538,537,1,0,0,0,539,557,1,0,0,0,540,541,
        10,6,0,0,541,542,5,59,0,0,542,556,3,56,28,7,543,544,10,5,0,0,544,
        545,7,8,0,0,545,556,3,56,28,6,546,547,10,4,0,0,547,548,7,9,0,0,548,
        556,3,56,28,5,549,550,10,3,0,0,550,551,7,10,0,0,551,556,3,56,28,
        4,552,553,10,2,0,0,553,554,7,11,0,0,554,556,3,56,28,3,555,540,1,
        0,0,0,555,543,1,0,0,0,555,546,1,0,0,0,555,549,1,0,0,0,555,552,1,
        0,0,0,556,559,1,0,0,0,557,555,1,0,0,0,557,558,1,0,0,0,558,57,1,0,
        0,0,559,557,1,0,0,0,560,604,5,78,0,0,561,604,5,79,0,0,562,604,5,
        81,0,0,563,564,5,85,0,0,564,565,5,71,0,0,565,568,3,56,28,0,566,567,
        5,75,0,0,567,569,3,56,28,0,568,566,1,0,0,0,568,569,1,0,0,0,569,570,
        1,0,0,0,570,571,5,77,0,0,571,572,3,56,28,0,572,573,5,72,0,0,573,
        604,1,0,0,0,574,580,5,84,0,0,575,577,5,71,0,0,576,578,3,26,13,0,
        577,576,1,0,0,0,577,578,1,0,0,0,578,579,1,0,0,0,579,581,5,72,0,0,
        580,575,1,0,0,0,580,581,1,0,0,0,581,604,1,0,0,0,582,583,7,12,0,0,
        583,585,5,71,0,0,584,586,3,26,13,0,585,584,1,0,0,0,585,586,1,0,0,
        0,586,589,1,0,0,0,587,588,5,75,0,0,588,590,3,28,14,0,589,587,1,0,
        0,0,589,590,1,0,0,0,590,591,1,0,0,0,591,604,5,72,0,0,592,593,5,85,
        0,0,593,594,5,73,0,0,594,595,3,26,13,0,595,596,5,74,0,0,596,604,
        1,0,0,0,597,604,5,83,0,0,598,604,5,85,0,0,599,600,5,71,0,0,600,601,
        3,56,28,0,601,602,5,72,0,0,602,604,1,0,0,0,603,560,1,0,0,0,603,561,
        1,0,0,0,603,562,1,0,0,0,603,563,1,0,0,0,603,574,1,0,0,0,603,582,
        1,0,0,0,603,592,1,0,0,0,603,597,1,0,0,0,603,598,1,0,0,0,603,599,
        1,0,0,0,604,59,1,0,0,0,68,63,69,72,75,89,93,96,104,109,130,133,149,
        153,176,186,195,205,218,223,246,249,257,260,273,282,285,289,295,
        297,303,311,319,326,331,340,344,348,355,365,369,375,387,394,401,
        410,421,426,439,451,459,478,484,491,497,506,514,518,525,532,538,
        555,557,568,577,580,585,589,603
    ]

class BBxParser ( Parser ):

    grammarFileName = "BBxParser.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'LET'", "<INVALID>", "'INPUT'", "'IF'", 
                     "'THEN'", "'ELSE'", "'ENDIF'", "'FI'", "'FOR'", "'TO'", 
                     "'STEP'", "'NEXT'", "'WHILE'", "'WEND'", "'REPEAT'", 
                     "'UNTIL'", "'SWITCH'", "'CASE'", "'DEFAULT'", "'BREAK'", 
                     "'SWEND'", "'GOTO'", "'GOSUB'", "'RETURN'", "'ON'", 
                     "'DIM'", "'READ'", "'DATA'", "'RESTORE'", "'EXITTO'", 
                     "'IOLIST'", "'IOL'", "'ALL'", "'DREAD'", "'OPEN'", 
                     "'CLOSE'", "'WRITE'", "'REMOVE'", "'RECORD'", "'SETERR'", 
                     "'RETRY'", "'PRECISION'", "'DEF'", "'FNEND'", "'FNERR'", 
                     "'END'", "'STOP'", "'CALL'", "'ENTER'", "'EXIT'", "'RUN'", 
                     "'RELEASE'", "'RESET'", "'WAIT'", "'SERIAL'", "'MKEYED'", 
                     "'AND'", "'OR'", "'^'", "'!'", "'*'", "'/'", "'+'", 
                     "'-'", "'<='", "'>='", "'<>'", "'<'", "'>'", "'='", 
                     "'('", "')'", "'['", "']'", "','", "';'", "':'", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'@'" ]

    symbolicNames = [ "<INVALID>", "LET", "PRINT", "INPUT", "IF", "THEN", 
                      "ELSE", "ENDIF", "FI", "FOR", "TO", "STEP", "NEXT", 
                      "WHILE", "WEND", "REPEAT", "UNTIL", "SWITCH", "CASE", 
                      "DEFAULT", "BREAK", "SWEND", "GOTO", "GOSUB", "RETURN", 
                      "ON", "DIM", "READ", "DATA", "RESTORE", "EXITTO", 
                      "IOLIST", "IOL", "ALL", "DREAD", "OPEN", "CLOSE", 
                      "WRITE", "REMOVE", "RECORD", "SETERR", "RETRY", "PRECISION", 
                      "DEF", "FNEND", "FNERR", "END", "STOP", "CALL", "ENTER", 
                      "EXIT", "RUN", "RELEASE", "RESET", "WAIT", "SERIAL", 
                      "MKEYED", "AND", "OR", "POW", "BANG", "STAR", "SLASH", 
                      "PLUS", "MINUS", "LE", "GE", "NE", "LT", "GT", "EQ", 
                      "LPAREN", "RPAREN", "LBRACK", "RBRACK", "COMMA", "SEMI", 
                      "COLON", "NUMBER", "STRING", "MNEMONIC", "HEXSTRING", 
                      "AT", "FIELDREF", "FNNAME", "IDENT", "CONTINUATION", 
                      "REMARK", "NEWLINE", "WS" ]

    RULE_program = 0
    RULE_line = 1
    RULE_lineNumber = 2
    RULE_label = 3
    RULE_statementList = 4
    RULE_statement = 5
    RULE_callArg = 6
    RULE_enterArg = 7
    RULE_createArgs = 8
    RULE_createArg = 9
    RULE_target = 10
    RULE_paramList = 11
    RULE_dataItem = 12
    RULE_exprList = 13
    RULE_fnEnd = 14
    RULE_printList = 15
    RULE_printItem = 16
    RULE_mnemonic = 17
    RULE_atPos = 18
    RULE_inputList = 19
    RULE_inputItem = 20
    RULE_verifyItem = 21
    RULE_ioOpts = 22
    RULE_ioOpt = 23
    RULE_lvalue = 24
    RULE_lvalueList = 25
    RULE_dimRange = 26
    RULE_dimItem = 27
    RULE_expr = 28
    RULE_primary = 29

    ruleNames =  [ "program", "line", "lineNumber", "label", "statementList", 
                   "statement", "callArg", "enterArg", "createArgs", "createArg", 
                   "target", "paramList", "dataItem", "exprList", "fnEnd", 
                   "printList", "printItem", "mnemonic", "atPos", "inputList", 
                   "inputItem", "verifyItem", "ioOpts", "ioOpt", "lvalue", 
                   "lvalueList", "dimRange", "dimItem", "expr", "primary" ]

    EOF = Token.EOF
    LET=1
    PRINT=2
    INPUT=3
    IF=4
    THEN=5
    ELSE=6
    ENDIF=7
    FI=8
    FOR=9
    TO=10
    STEP=11
    NEXT=12
    WHILE=13
    WEND=14
    REPEAT=15
    UNTIL=16
    SWITCH=17
    CASE=18
    DEFAULT=19
    BREAK=20
    SWEND=21
    GOTO=22
    GOSUB=23
    RETURN=24
    ON=25
    DIM=26
    READ=27
    DATA=28
    RESTORE=29
    EXITTO=30
    IOLIST=31
    IOL=32
    ALL=33
    DREAD=34
    OPEN=35
    CLOSE=36
    WRITE=37
    REMOVE=38
    RECORD=39
    SETERR=40
    RETRY=41
    PRECISION=42
    DEF=43
    FNEND=44
    FNERR=45
    END=46
    STOP=47
    CALL=48
    ENTER=49
    EXIT=50
    RUN=51
    RELEASE=52
    RESET=53
    WAIT=54
    SERIAL=55
    MKEYED=56
    AND=57
    OR=58
    POW=59
    BANG=60
    STAR=61
    SLASH=62
    PLUS=63
    MINUS=64
    LE=65
    GE=66
    NE=67
    LT=68
    GT=69
    EQ=70
    LPAREN=71
    RPAREN=72
    LBRACK=73
    RBRACK=74
    COMMA=75
    SEMI=76
    COLON=77
    NUMBER=78
    STRING=79
    MNEMONIC=80
    HEXSTRING=81
    AT=82
    FIELDREF=83
    FNNAME=84
    IDENT=85
    CONTINUATION=86
    REMARK=87
    NEWLINE=88
    WS=89

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(BBxParser.EOF, 0)

        def line(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.LineContext)
            else:
                return self.getTypedRuleContext(BBxParser.LineContext,i)


        def getRuleIndex(self):
            return BBxParser.RULE_program

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = BBxParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 63
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 144114625435136990) != 0) or ((((_la - 78)) & ~0x3f) == 0 and ((1 << (_la - 78)) & 1185) != 0):
                self.state = 60
                self.line()
                self.state = 65
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 66
            self.match(BBxParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LineContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NEWLINE(self):
            return self.getToken(BBxParser.NEWLINE, 0)

        def lineNumber(self):
            return self.getTypedRuleContext(BBxParser.LineNumberContext,0)


        def label(self):
            return self.getTypedRuleContext(BBxParser.LabelContext,0)


        def statementList(self):
            return self.getTypedRuleContext(BBxParser.StatementListContext,0)


        def getRuleIndex(self):
            return BBxParser.RULE_line

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLine" ):
                return visitor.visitLine(self)
            else:
                return visitor.visitChildren(self)




    def line(self):

        localctx = BBxParser.LineContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_line)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 69
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==78:
                self.state = 68
                self.lineNumber()


            self.state = 72
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                self.state = 71
                self.label()


            self.state = 75
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 144114625435136990) != 0) or _la==83 or _la==85:
                self.state = 74
                self.statementList()


            self.state = 77
            self.match(BBxParser.NEWLINE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LineNumberContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMBER(self):
            return self.getToken(BBxParser.NUMBER, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_lineNumber

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLineNumber" ):
                return visitor.visitLineNumber(self)
            else:
                return visitor.visitChildren(self)




    def lineNumber(self):

        localctx = BBxParser.LineNumberContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_lineNumber)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 79
            self.match(BBxParser.NUMBER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LabelContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_label

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLabel" ):
                return visitor.visitLabel(self)
            else:
                return visitor.visitChildren(self)




    def label(self):

        localctx = BBxParser.LabelContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_label)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 81
            self.match(BBxParser.IDENT)
            self.state = 82
            self.match(BBxParser.COLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.StatementContext)
            else:
                return self.getTypedRuleContext(BBxParser.StatementContext,i)


        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.SEMI)
            else:
                return self.getToken(BBxParser.SEMI, i)

        def getRuleIndex(self):
            return BBxParser.RULE_statementList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatementList" ):
                return visitor.visitStatementList(self)
            else:
                return visitor.visitChildren(self)




    def statementList(self):

        localctx = BBxParser.StatementListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_statementList)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 84
            self.statement()
            self.state = 89
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,4,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 85
                    self.match(BBxParser.SEMI)
                    self.state = 86
                    self.statement() 
                self.state = 91
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,4,self._ctx)

            self.state = 93
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.state = 92
                self.match(BBxParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_statement

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class AssignStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def lvalue(self):
            return self.getTypedRuleContext(BBxParser.LvalueContext,0)

        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def LET(self):
            return self.getToken(BBxParser.LET, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignStmt" ):
                return visitor.visitAssignStmt(self)
            else:
                return visitor.visitChildren(self)


    class PrintStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def PRINT(self):
            return self.getToken(BBxParser.PRINT, 0)
        def WRITE(self):
            return self.getToken(BBxParser.WRITE, 0)
        def printList(self):
            return self.getTypedRuleContext(BBxParser.PrintListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintStmt" ):
                return visitor.visitPrintStmt(self)
            else:
                return visitor.visitChildren(self)


    class PrintFileStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def PRINT(self):
            return self.getToken(BBxParser.PRINT, 0)
        def WRITE(self):
            return self.getToken(BBxParser.WRITE, 0)
        def printList(self):
            return self.getTypedRuleContext(BBxParser.PrintListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintFileStmt" ):
                return visitor.visitPrintFileStmt(self)
            else:
                return visitor.visitChildren(self)


    class WriteRecordStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def RECORD(self):
            return self.getToken(BBxParser.RECORD, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def PRINT(self):
            return self.getToken(BBxParser.PRINT, 0)
        def WRITE(self):
            return self.getToken(BBxParser.WRITE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWriteRecordStmt" ):
                return visitor.visitWriteRecordStmt(self)
            else:
                return visitor.visitChildren(self)


    class InputStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INPUT(self):
            return self.getToken(BBxParser.INPUT, 0)
        def inputList(self):
            return self.getTypedRuleContext(BBxParser.InputListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInputStmt" ):
                return visitor.visitInputStmt(self)
            else:
                return visitor.visitChildren(self)


    class InputFileStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INPUT(self):
            return self.getToken(BBxParser.INPUT, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def inputList(self):
            return self.getTypedRuleContext(BBxParser.InputListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInputFileStmt" ):
                return visitor.visitInputFileStmt(self)
            else:
                return visitor.visitChildren(self)


    class IolistStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IOLIST(self):
            return self.getToken(BBxParser.IOLIST, 0)
        def printList(self):
            return self.getTypedRuleContext(BBxParser.PrintListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIolistStmt" ):
                return visitor.visitIolistStmt(self)
            else:
                return visitor.visitChildren(self)


    class IfInlineStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IF(self):
            return self.getToken(BBxParser.IF, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def THEN(self):
            return self.getToken(BBxParser.THEN, 0)
        def statementList(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.StatementListContext)
            else:
                return self.getTypedRuleContext(BBxParser.StatementListContext,i)

        def ELSE(self):
            return self.getToken(BBxParser.ELSE, 0)
        def FI(self):
            return self.getToken(BBxParser.FI, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfInlineStmt" ):
                return visitor.visitIfInlineStmt(self)
            else:
                return visitor.visitChildren(self)


    class IfBlockStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IF(self):
            return self.getToken(BBxParser.IF, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def THEN(self):
            return self.getToken(BBxParser.THEN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfBlockStmt" ):
                return visitor.visitIfBlockStmt(self)
            else:
                return visitor.visitChildren(self)


    class ElseStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ELSE(self):
            return self.getToken(BBxParser.ELSE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitElseStmt" ):
                return visitor.visitElseStmt(self)
            else:
                return visitor.visitChildren(self)


    class EndifStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ENDIF(self):
            return self.getToken(BBxParser.ENDIF, 0)
        def FI(self):
            return self.getToken(BBxParser.FI, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEndifStmt" ):
                return visitor.visitEndifStmt(self)
            else:
                return visitor.visitChildren(self)


    class ForStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FOR(self):
            return self.getToken(BBxParser.FOR, 0)
        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def TO(self):
            return self.getToken(BBxParser.TO, 0)
        def STEP(self):
            return self.getToken(BBxParser.STEP, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForStmt" ):
                return visitor.visitForStmt(self)
            else:
                return visitor.visitChildren(self)


    class NextStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NEXT(self):
            return self.getToken(BBxParser.NEXT, 0)
        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNextStmt" ):
                return visitor.visitNextStmt(self)
            else:
                return visitor.visitChildren(self)


    class WhileStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def WHILE(self):
            return self.getToken(BBxParser.WHILE, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhileStmt" ):
                return visitor.visitWhileStmt(self)
            else:
                return visitor.visitChildren(self)


    class WendStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def WEND(self):
            return self.getToken(BBxParser.WEND, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWendStmt" ):
                return visitor.visitWendStmt(self)
            else:
                return visitor.visitChildren(self)


    class RepeatStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def REPEAT(self):
            return self.getToken(BBxParser.REPEAT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRepeatStmt" ):
                return visitor.visitRepeatStmt(self)
            else:
                return visitor.visitChildren(self)


    class UntilStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def UNTIL(self):
            return self.getToken(BBxParser.UNTIL, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUntilStmt" ):
                return visitor.visitUntilStmt(self)
            else:
                return visitor.visitChildren(self)


    class SwitchStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SWITCH(self):
            return self.getToken(BBxParser.SWITCH, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSwitchStmt" ):
                return visitor.visitSwitchStmt(self)
            else:
                return visitor.visitChildren(self)


    class DefaultStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CASE(self):
            return self.getToken(BBxParser.CASE, 0)
        def DEFAULT(self):
            return self.getToken(BBxParser.DEFAULT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefaultStmt" ):
                return visitor.visitDefaultStmt(self)
            else:
                return visitor.visitChildren(self)


    class CaseStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CASE(self):
            return self.getToken(BBxParser.CASE, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCaseStmt" ):
                return visitor.visitCaseStmt(self)
            else:
                return visitor.visitChildren(self)


    class BreakStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def BREAK(self):
            return self.getToken(BBxParser.BREAK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBreakStmt" ):
                return visitor.visitBreakStmt(self)
            else:
                return visitor.visitChildren(self)


    class SwendStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SWEND(self):
            return self.getToken(BBxParser.SWEND, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSwendStmt" ):
                return visitor.visitSwendStmt(self)
            else:
                return visitor.visitChildren(self)


    class GotoStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def GOTO(self):
            return self.getToken(BBxParser.GOTO, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGotoStmt" ):
                return visitor.visitGotoStmt(self)
            else:
                return visitor.visitChildren(self)


    class GosubStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def GOSUB(self):
            return self.getToken(BBxParser.GOSUB, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGosubStmt" ):
                return visitor.visitGosubStmt(self)
            else:
                return visitor.visitChildren(self)


    class ReturnStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def RETURN(self):
            return self.getToken(BBxParser.RETURN, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturnStmt" ):
                return visitor.visitReturnStmt(self)
            else:
                return visitor.visitChildren(self)


    class OnStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ON(self):
            return self.getToken(BBxParser.ON, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def target(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.TargetContext)
            else:
                return self.getTypedRuleContext(BBxParser.TargetContext,i)

        def GOTO(self):
            return self.getToken(BBxParser.GOTO, 0)
        def GOSUB(self):
            return self.getToken(BBxParser.GOSUB, 0)
        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOnStmt" ):
                return visitor.visitOnStmt(self)
            else:
                return visitor.visitChildren(self)


    class DimStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DIM(self):
            return self.getToken(BBxParser.DIM, 0)
        def dimItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.DimItemContext)
            else:
                return self.getTypedRuleContext(BBxParser.DimItemContext,i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDimStmt" ):
                return visitor.visitDimStmt(self)
            else:
                return visitor.visitChildren(self)


    class ReadDataStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def inputList(self):
            return self.getTypedRuleContext(BBxParser.InputListContext,0)

        def READ(self):
            return self.getToken(BBxParser.READ, 0)
        def DREAD(self):
            return self.getToken(BBxParser.DREAD, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReadDataStmt" ):
                return visitor.visitReadDataStmt(self)
            else:
                return visitor.visitChildren(self)


    class ExittoStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def EXITTO(self):
            return self.getToken(BBxParser.EXITTO, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExittoStmt" ):
                return visitor.visitExittoStmt(self)
            else:
                return visitor.visitChildren(self)


    class ReadFileStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def READ(self):
            return self.getToken(BBxParser.READ, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def inputList(self):
            return self.getTypedRuleContext(BBxParser.InputListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReadFileStmt" ):
                return visitor.visitReadFileStmt(self)
            else:
                return visitor.visitChildren(self)


    class ReadRecordStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def READ(self):
            return self.getToken(BBxParser.READ, 0)
        def RECORD(self):
            return self.getToken(BBxParser.RECORD, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def lvalue(self):
            return self.getTypedRuleContext(BBxParser.LvalueContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReadRecordStmt" ):
                return visitor.visitReadRecordStmt(self)
            else:
                return visitor.visitChildren(self)


    class DataStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DATA(self):
            return self.getToken(BBxParser.DATA, 0)
        def dataItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.DataItemContext)
            else:
                return self.getTypedRuleContext(BBxParser.DataItemContext,i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDataStmt" ):
                return visitor.visitDataStmt(self)
            else:
                return visitor.visitChildren(self)


    class RestoreStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def RESTORE(self):
            return self.getToken(BBxParser.RESTORE, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRestoreStmt" ):
                return visitor.visitRestoreStmt(self)
            else:
                return visitor.visitChildren(self)


    class OpenStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def OPEN(self):
            return self.getToken(BBxParser.OPEN, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOpenStmt" ):
                return visitor.visitOpenStmt(self)
            else:
                return visitor.visitChildren(self)


    class SerialStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SERIAL(self):
            return self.getToken(BBxParser.SERIAL, 0)
        def createArgs(self):
            return self.getTypedRuleContext(BBxParser.CreateArgsContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSerialStmt" ):
                return visitor.visitSerialStmt(self)
            else:
                return visitor.visitChildren(self)


    class MkeyedStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def MKEYED(self):
            return self.getToken(BBxParser.MKEYED, 0)
        def createArgs(self):
            return self.getTypedRuleContext(BBxParser.CreateArgsContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMkeyedStmt" ):
                return visitor.visitMkeyedStmt(self)
            else:
                return visitor.visitChildren(self)


    class CloseStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CLOSE(self):
            return self.getToken(BBxParser.CLOSE, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCloseStmt" ):
                return visitor.visitCloseStmt(self)
            else:
                return visitor.visitChildren(self)


    class RemoveStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def REMOVE(self):
            return self.getToken(BBxParser.REMOVE, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRemoveStmt" ):
                return visitor.visitRemoveStmt(self)
            else:
                return visitor.visitChildren(self)


    class SeterrStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SETERR(self):
            return self.getToken(BBxParser.SETERR, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSeterrStmt" ):
                return visitor.visitSeterrStmt(self)
            else:
                return visitor.visitChildren(self)


    class RetryStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def RETRY(self):
            return self.getToken(BBxParser.RETRY, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRetryStmt" ):
                return visitor.visitRetryStmt(self)
            else:
                return visitor.visitChildren(self)


    class PrecisionStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def PRECISION(self):
            return self.getToken(BBxParser.PRECISION, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrecisionStmt" ):
                return visitor.visitPrecisionStmt(self)
            else:
                return visitor.visitChildren(self)


    class DefInlineStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DEF(self):
            return self.getToken(BBxParser.DEF, 0)
        def FNNAME(self):
            return self.getToken(BBxParser.FNNAME, 0)
        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def paramList(self):
            return self.getTypedRuleContext(BBxParser.ParamListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefInlineStmt" ):
                return visitor.visitDefInlineStmt(self)
            else:
                return visitor.visitChildren(self)


    class DefBlockStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DEF(self):
            return self.getToken(BBxParser.DEF, 0)
        def FNNAME(self):
            return self.getToken(BBxParser.FNNAME, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def paramList(self):
            return self.getTypedRuleContext(BBxParser.ParamListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefBlockStmt" ):
                return visitor.visitDefBlockStmt(self)
            else:
                return visitor.visitChildren(self)


    class FnendStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FNEND(self):
            return self.getToken(BBxParser.FNEND, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFnendStmt" ):
                return visitor.visitFnendStmt(self)
            else:
                return visitor.visitChildren(self)


    class FnerrStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FNERR(self):
            return self.getToken(BBxParser.FNERR, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFnerrStmt" ):
                return visitor.visitFnerrStmt(self)
            else:
                return visitor.visitChildren(self)


    class EndStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def END(self):
            return self.getToken(BBxParser.END, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEndStmt" ):
                return visitor.visitEndStmt(self)
            else:
                return visitor.visitChildren(self)


    class StopStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STOP(self):
            return self.getToken(BBxParser.STOP, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStopStmt" ):
                return visitor.visitStopStmt(self)
            else:
                return visitor.visitChildren(self)


    class CallStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CALL(self):
            return self.getToken(BBxParser.CALL, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)
        def callArg(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.CallArgContext)
            else:
                return self.getTypedRuleContext(BBxParser.CallArgContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCallStmt" ):
                return visitor.visitCallStmt(self)
            else:
                return visitor.visitChildren(self)


    class EnterStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ENTER(self):
            return self.getToken(BBxParser.ENTER, 0)
        def enterArg(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.EnterArgContext)
            else:
                return self.getTypedRuleContext(BBxParser.EnterArgContext,i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEnterStmt" ):
                return visitor.visitEnterStmt(self)
            else:
                return visitor.visitChildren(self)


    class ExitStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def EXIT(self):
            return self.getToken(BBxParser.EXIT, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExitStmt" ):
                return visitor.visitExitStmt(self)
            else:
                return visitor.visitChildren(self)


    class RunStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def RUN(self):
            return self.getToken(BBxParser.RUN, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)
        def ioOpt(self):
            return self.getTypedRuleContext(BBxParser.IoOptContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRunStmt" ):
                return visitor.visitRunStmt(self)
            else:
                return visitor.visitChildren(self)


    class ReleaseStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def RELEASE(self):
            return self.getToken(BBxParser.RELEASE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReleaseStmt" ):
                return visitor.visitReleaseStmt(self)
            else:
                return visitor.visitChildren(self)


    class ResetStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def RESET(self):
            return self.getToken(BBxParser.RESET, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitResetStmt" ):
                return visitor.visitResetStmt(self)
            else:
                return visitor.visitChildren(self)


    class WaitStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def WAIT(self):
            return self.getToken(BBxParser.WAIT, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWaitStmt" ):
                return visitor.visitWaitStmt(self)
            else:
                return visitor.visitChildren(self)



    def statement(self):

        localctx = BBxParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_statement)
        self._la = 0 # Token type
        try:
            self.state = 303
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,29,self._ctx)
            if la_ == 1:
                localctx = BBxParser.AssignStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 96
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==1:
                    self.state = 95
                    self.match(BBxParser.LET)


                self.state = 98
                self.lvalue()
                self.state = 99
                self.match(BBxParser.EQ)
                self.state = 100
                self.expr(0)
                pass

            elif la_ == 2:
                localctx = BBxParser.PrintStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 102
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==37):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 104
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 32)) & ~0x3f) == 0 and ((1 << (_la - 32)) & 17944586802429953) != 0):
                    self.state = 103
                    self.printList()


                pass

            elif la_ == 3:
                localctx = BBxParser.PrintFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 106
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==37):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 107
                self.ioOpts()
                self.state = 109
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 32)) & ~0x3f) == 0 and ((1 << (_la - 32)) & 17944586802429953) != 0):
                    self.state = 108
                    self.printList()


                pass

            elif la_ == 4:
                localctx = BBxParser.WriteRecordStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 111
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==37):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 112
                self.match(BBxParser.RECORD)
                self.state = 113
                self.ioOpts()
                self.state = 114
                self.expr(0)
                pass

            elif la_ == 5:
                localctx = BBxParser.InputStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 116
                self.match(BBxParser.INPUT)
                self.state = 117
                self.inputList()
                pass

            elif la_ == 6:
                localctx = BBxParser.InputFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 118
                self.match(BBxParser.INPUT)
                self.state = 119
                self.ioOpts()
                self.state = 120
                self.inputList()
                pass

            elif la_ == 7:
                localctx = BBxParser.IolistStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 122
                self.match(BBxParser.IOLIST)
                self.state = 123
                self.printList()
                pass

            elif la_ == 8:
                localctx = BBxParser.IfInlineStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 124
                self.match(BBxParser.IF)
                self.state = 125
                self.expr(0)
                self.state = 126
                self.match(BBxParser.THEN)
                self.state = 127
                self.statementList()
                self.state = 130
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,9,self._ctx)
                if la_ == 1:
                    self.state = 128
                    self.match(BBxParser.ELSE)
                    self.state = 129
                    self.statementList()


                self.state = 133
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
                if la_ == 1:
                    self.state = 132
                    self.match(BBxParser.FI)


                pass

            elif la_ == 9:
                localctx = BBxParser.IfBlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 135
                self.match(BBxParser.IF)
                self.state = 136
                self.expr(0)
                self.state = 137
                self.match(BBxParser.THEN)
                pass

            elif la_ == 10:
                localctx = BBxParser.ElseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 139
                self.match(BBxParser.ELSE)
                pass

            elif la_ == 11:
                localctx = BBxParser.EndifStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 11)
                self.state = 140
                _la = self._input.LA(1)
                if not(_la==7 or _la==8):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass

            elif la_ == 12:
                localctx = BBxParser.ForStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 12)
                self.state = 141
                self.match(BBxParser.FOR)
                self.state = 142
                self.match(BBxParser.IDENT)
                self.state = 143
                self.match(BBxParser.EQ)
                self.state = 144
                self.expr(0)
                self.state = 145
                self.match(BBxParser.TO)
                self.state = 146
                self.expr(0)
                self.state = 149
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==11:
                    self.state = 147
                    self.match(BBxParser.STEP)
                    self.state = 148
                    self.expr(0)


                pass

            elif la_ == 13:
                localctx = BBxParser.NextStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 13)
                self.state = 151
                self.match(BBxParser.NEXT)
                self.state = 153
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==85:
                    self.state = 152
                    self.match(BBxParser.IDENT)


                pass

            elif la_ == 14:
                localctx = BBxParser.WhileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 14)
                self.state = 155
                self.match(BBxParser.WHILE)
                self.state = 156
                self.expr(0)
                pass

            elif la_ == 15:
                localctx = BBxParser.WendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 15)
                self.state = 157
                self.match(BBxParser.WEND)
                pass

            elif la_ == 16:
                localctx = BBxParser.RepeatStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 16)
                self.state = 158
                self.match(BBxParser.REPEAT)
                pass

            elif la_ == 17:
                localctx = BBxParser.UntilStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 17)
                self.state = 159
                self.match(BBxParser.UNTIL)
                self.state = 160
                self.expr(0)
                pass

            elif la_ == 18:
                localctx = BBxParser.SwitchStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 18)
                self.state = 161
                self.match(BBxParser.SWITCH)
                self.state = 162
                self.expr(0)
                pass

            elif la_ == 19:
                localctx = BBxParser.DefaultStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 19)
                self.state = 163
                self.match(BBxParser.CASE)
                self.state = 164
                self.match(BBxParser.DEFAULT)
                pass

            elif la_ == 20:
                localctx = BBxParser.CaseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 20)
                self.state = 165
                self.match(BBxParser.CASE)
                self.state = 166
                self.expr(0)
                pass

            elif la_ == 21:
                localctx = BBxParser.DefaultStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 21)
                self.state = 167
                self.match(BBxParser.DEFAULT)
                pass

            elif la_ == 22:
                localctx = BBxParser.BreakStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 22)
                self.state = 168
                self.match(BBxParser.BREAK)
                pass

            elif la_ == 23:
                localctx = BBxParser.SwendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 23)
                self.state = 169
                self.match(BBxParser.SWEND)
                pass

            elif la_ == 24:
                localctx = BBxParser.GotoStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 24)
                self.state = 170
                self.match(BBxParser.GOTO)
                self.state = 171
                self.target()
                pass

            elif la_ == 25:
                localctx = BBxParser.GosubStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 25)
                self.state = 172
                self.match(BBxParser.GOSUB)
                self.state = 173
                self.target()
                pass

            elif la_ == 26:
                localctx = BBxParser.ReturnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 26)
                self.state = 174
                self.match(BBxParser.RETURN)
                self.state = 176
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 57)) & ~0x3f) == 0 and ((1 << (_la - 57)) & 492847305) != 0):
                    self.state = 175
                    self.expr(0)


                pass

            elif la_ == 27:
                localctx = BBxParser.OnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 27)
                self.state = 178
                self.match(BBxParser.ON)
                self.state = 179
                self.expr(0)
                self.state = 180
                _la = self._input.LA(1)
                if not(_la==22 or _la==23):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 181
                self.target()
                self.state = 186
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==75:
                    self.state = 182
                    self.match(BBxParser.COMMA)
                    self.state = 183
                    self.target()
                    self.state = 188
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 28:
                localctx = BBxParser.DimStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 28)
                self.state = 189
                self.match(BBxParser.DIM)
                self.state = 190
                self.dimItem()
                self.state = 195
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==75:
                    self.state = 191
                    self.match(BBxParser.COMMA)
                    self.state = 192
                    self.dimItem()
                    self.state = 197
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 29:
                localctx = BBxParser.ReadDataStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 29)
                self.state = 198
                _la = self._input.LA(1)
                if not(_la==27 or _la==34):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 199
                self.inputList()
                pass

            elif la_ == 30:
                localctx = BBxParser.ExittoStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 30)
                self.state = 200
                self.match(BBxParser.EXITTO)
                self.state = 201
                self.target()
                pass

            elif la_ == 31:
                localctx = BBxParser.ReadFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 31)
                self.state = 202
                self.match(BBxParser.READ)
                self.state = 203
                self.ioOpts()
                self.state = 205
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 32)) & ~0x3f) == 0 and ((1 << (_la - 32)) & 12807111977205761) != 0):
                    self.state = 204
                    self.inputList()


                pass

            elif la_ == 32:
                localctx = BBxParser.ReadRecordStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 32)
                self.state = 207
                self.match(BBxParser.READ)
                self.state = 208
                self.match(BBxParser.RECORD)
                self.state = 209
                self.ioOpts()
                self.state = 210
                self.lvalue()
                pass

            elif la_ == 33:
                localctx = BBxParser.DataStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 33)
                self.state = 212
                self.match(BBxParser.DATA)
                self.state = 213
                self.dataItem()
                self.state = 218
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==75:
                    self.state = 214
                    self.match(BBxParser.COMMA)
                    self.state = 215
                    self.dataItem()
                    self.state = 220
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 34:
                localctx = BBxParser.RestoreStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 34)
                self.state = 221
                self.match(BBxParser.RESTORE)
                self.state = 223
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==78 or _la==85:
                    self.state = 222
                    self.target()


                pass

            elif la_ == 35:
                localctx = BBxParser.OpenStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 35)
                self.state = 225
                self.match(BBxParser.OPEN)
                self.state = 226
                self.ioOpts()
                self.state = 227
                self.expr(0)
                pass

            elif la_ == 36:
                localctx = BBxParser.SerialStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 36)
                self.state = 229
                self.match(BBxParser.SERIAL)
                self.state = 230
                self.createArgs()
                pass

            elif la_ == 37:
                localctx = BBxParser.MkeyedStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 37)
                self.state = 231
                self.match(BBxParser.MKEYED)
                self.state = 232
                self.createArgs()
                pass

            elif la_ == 38:
                localctx = BBxParser.CloseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 38)
                self.state = 233
                self.match(BBxParser.CLOSE)
                self.state = 234
                self.ioOpts()
                pass

            elif la_ == 39:
                localctx = BBxParser.RemoveStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 39)
                self.state = 235
                self.match(BBxParser.REMOVE)
                self.state = 236
                self.ioOpts()
                pass

            elif la_ == 40:
                localctx = BBxParser.SeterrStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 40)
                self.state = 237
                self.match(BBxParser.SETERR)
                self.state = 238
                self.target()
                pass

            elif la_ == 41:
                localctx = BBxParser.RetryStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 41)
                self.state = 239
                self.match(BBxParser.RETRY)
                pass

            elif la_ == 42:
                localctx = BBxParser.PrecisionStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 42)
                self.state = 240
                self.match(BBxParser.PRECISION)
                self.state = 241
                self.expr(0)
                pass

            elif la_ == 43:
                localctx = BBxParser.DefInlineStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 43)
                self.state = 242
                self.match(BBxParser.DEF)
                self.state = 243
                self.match(BBxParser.FNNAME)
                self.state = 249
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==71:
                    self.state = 244
                    self.match(BBxParser.LPAREN)
                    self.state = 246
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==85:
                        self.state = 245
                        self.paramList()


                    self.state = 248
                    self.match(BBxParser.RPAREN)


                self.state = 251
                self.match(BBxParser.EQ)
                self.state = 252
                self.expr(0)
                pass

            elif la_ == 44:
                localctx = BBxParser.DefBlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 44)
                self.state = 253
                self.match(BBxParser.DEF)
                self.state = 254
                self.match(BBxParser.FNNAME)
                self.state = 260
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==71:
                    self.state = 255
                    self.match(BBxParser.LPAREN)
                    self.state = 257
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==85:
                        self.state = 256
                        self.paramList()


                    self.state = 259
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 45:
                localctx = BBxParser.FnendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 45)
                self.state = 262
                self.match(BBxParser.FNEND)
                pass

            elif la_ == 46:
                localctx = BBxParser.FnerrStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 46)
                self.state = 263
                self.match(BBxParser.FNERR)
                self.state = 264
                self.expr(0)
                pass

            elif la_ == 47:
                localctx = BBxParser.EndStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 47)
                self.state = 265
                self.match(BBxParser.END)
                pass

            elif la_ == 48:
                localctx = BBxParser.StopStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 48)
                self.state = 266
                self.match(BBxParser.STOP)
                pass

            elif la_ == 49:
                localctx = BBxParser.CallStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 49)
                self.state = 267
                self.match(BBxParser.CALL)
                self.state = 268
                self.expr(0)
                self.state = 273
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==75:
                    self.state = 269
                    self.match(BBxParser.COMMA)
                    self.state = 270
                    self.callArg()
                    self.state = 275
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 50:
                localctx = BBxParser.EnterStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 50)
                self.state = 276
                self.match(BBxParser.ENTER)
                self.state = 285
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==46 or _la==85:
                    self.state = 277
                    self.enterArg()
                    self.state = 282
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while _la==75:
                        self.state = 278
                        self.match(BBxParser.COMMA)
                        self.state = 279
                        self.enterArg()
                        self.state = 284
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)



                pass

            elif la_ == 51:
                localctx = BBxParser.ExitStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 51)
                self.state = 287
                self.match(BBxParser.EXIT)
                self.state = 289
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 57)) & ~0x3f) == 0 and ((1 << (_la - 57)) & 492847305) != 0):
                    self.state = 288
                    self.expr(0)


                pass

            elif la_ == 52:
                localctx = BBxParser.RunStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 52)
                self.state = 291
                self.match(BBxParser.RUN)
                self.state = 297
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 57)) & ~0x3f) == 0 and ((1 << (_la - 57)) & 492847305) != 0):
                    self.state = 292
                    self.expr(0)
                    self.state = 295
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==75:
                        self.state = 293
                        self.match(BBxParser.COMMA)
                        self.state = 294
                        self.ioOpt()




                pass

            elif la_ == 53:
                localctx = BBxParser.ReleaseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 53)
                self.state = 299
                self.match(BBxParser.RELEASE)
                pass

            elif la_ == 54:
                localctx = BBxParser.ResetStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 54)
                self.state = 300
                self.match(BBxParser.RESET)
                pass

            elif la_ == 55:
                localctx = BBxParser.WaitStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 55)
                self.state = 301
                self.match(BBxParser.WAIT)
                self.state = 302
                self.expr(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CallArgContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_callArg

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class CallAllContext(CallArgContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.CallArgContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)
        def ALL(self):
            return self.getToken(BBxParser.ALL, 0)
        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCallAll" ):
                return visitor.visitCallAll(self)
            else:
                return visitor.visitChildren(self)


    class CallOptContext(CallArgContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.CallArgContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ioOpt(self):
            return self.getTypedRuleContext(BBxParser.IoOptContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCallOpt" ):
                return visitor.visitCallOpt(self)
            else:
                return visitor.visitChildren(self)


    class CallValContext(CallArgContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.CallArgContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCallVal" ):
                return visitor.visitCallVal(self)
            else:
                return visitor.visitChildren(self)



    def callArg(self):

        localctx = BBxParser.CallArgContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_callArg)
        try:
            self.state = 311
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,30,self._ctx)
            if la_ == 1:
                localctx = BBxParser.CallAllContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 305
                self.match(BBxParser.IDENT)
                self.state = 306
                self.match(BBxParser.LBRACK)
                self.state = 307
                self.match(BBxParser.ALL)
                self.state = 308
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 2:
                localctx = BBxParser.CallOptContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 309
                self.ioOpt()
                pass

            elif la_ == 3:
                localctx = BBxParser.CallValContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 310
                self.expr(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EnterArgContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_enterArg

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class EnterAllContext(EnterArgContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.EnterArgContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)
        def ALL(self):
            return self.getToken(BBxParser.ALL, 0)
        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEnterAll" ):
                return visitor.visitEnterAll(self)
            else:
                return visitor.visitChildren(self)


    class EnterOptContext(EnterArgContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.EnterArgContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ioOpt(self):
            return self.getTypedRuleContext(BBxParser.IoOptContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEnterOpt" ):
                return visitor.visitEnterOpt(self)
            else:
                return visitor.visitChildren(self)


    class EnterVarContext(EnterArgContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.EnterArgContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEnterVar" ):
                return visitor.visitEnterVar(self)
            else:
                return visitor.visitChildren(self)



    def enterArg(self):

        localctx = BBxParser.EnterArgContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_enterArg)
        try:
            self.state = 319
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,31,self._ctx)
            if la_ == 1:
                localctx = BBxParser.EnterAllContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 313
                self.match(BBxParser.IDENT)
                self.state = 314
                self.match(BBxParser.LBRACK)
                self.state = 315
                self.match(BBxParser.ALL)
                self.state = 316
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 2:
                localctx = BBxParser.EnterOptContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 317
                self.ioOpt()
                pass

            elif la_ == 3:
                localctx = BBxParser.EnterVarContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 318
                self.match(BBxParser.IDENT)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CreateArgsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def createArg(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.CreateArgContext)
            else:
                return self.getTypedRuleContext(BBxParser.CreateArgContext,i)


        def getRuleIndex(self):
            return BBxParser.RULE_createArgs

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCreateArgs" ):
                return visitor.visitCreateArgs(self)
            else:
                return visitor.visitChildren(self)




    def createArgs(self):

        localctx = BBxParser.CreateArgsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_createArgs)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 321
            self.expr(0)
            self.state = 326
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==75:
                self.state = 322
                self.match(BBxParser.COMMA)
                self.state = 323
                self.createArg()
                self.state = 328
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CreateArgContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ioOpt(self):
            return self.getTypedRuleContext(BBxParser.IoOptContext,0)


        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def getRuleIndex(self):
            return BBxParser.RULE_createArg

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCreateArg" ):
                return visitor.visitCreateArg(self)
            else:
                return visitor.visitChildren(self)




    def createArg(self):

        localctx = BBxParser.CreateArgContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_createArg)
        try:
            self.state = 331
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,33,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 329
                self.ioOpt()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 330
                self.expr(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TargetContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def NUMBER(self):
            return self.getToken(BBxParser.NUMBER, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_target

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTarget" ):
                return visitor.visitTarget(self)
            else:
                return visitor.visitChildren(self)




    def target(self):

        localctx = BBxParser.TargetContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_target)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 333
            _la = self._input.LA(1)
            if not(_la==78 or _la==85):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.IDENT)
            else:
                return self.getToken(BBxParser.IDENT, i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def getRuleIndex(self):
            return BBxParser.RULE_paramList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParamList" ):
                return visitor.visitParamList(self)
            else:
                return visitor.visitChildren(self)




    def paramList(self):

        localctx = BBxParser.ParamListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_paramList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 335
            self.match(BBxParser.IDENT)
            self.state = 340
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==75:
                self.state = 336
                self.match(BBxParser.COMMA)
                self.state = 337
                self.match(BBxParser.IDENT)
                self.state = 342
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DataItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMBER(self):
            return self.getToken(BBxParser.NUMBER, 0)

        def MINUS(self):
            return self.getToken(BBxParser.MINUS, 0)

        def STRING(self):
            return self.getToken(BBxParser.STRING, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_dataItem

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDataItem" ):
                return visitor.visitDataItem(self)
            else:
                return visitor.visitChildren(self)




    def dataItem(self):

        localctx = BBxParser.DataItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_dataItem)
        self._la = 0 # Token type
        try:
            self.state = 348
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [64, 78]:
                self.enterOuterAlt(localctx, 1)
                self.state = 344
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==64:
                    self.state = 343
                    self.match(BBxParser.MINUS)


                self.state = 346
                self.match(BBxParser.NUMBER)
                pass
            elif token in [79]:
                self.enterOuterAlt(localctx, 2)
                self.state = 347
                self.match(BBxParser.STRING)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def getRuleIndex(self):
            return BBxParser.RULE_exprList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprList" ):
                return visitor.visitExprList(self)
            else:
                return visitor.visitChildren(self)




    def exprList(self):

        localctx = BBxParser.ExprListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_exprList)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 350
            self.expr(0)
            self.state = 355
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,37,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 351
                    self.match(BBxParser.COMMA)
                    self.state = 352
                    self.expr(0) 
                self.state = 357
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,37,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FnEndContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def END(self):
            return self.getToken(BBxParser.END, 0)

        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def getRuleIndex(self):
            return BBxParser.RULE_fnEnd

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFnEnd" ):
                return visitor.visitFnEnd(self)
            else:
                return visitor.visitChildren(self)




    def fnEnd(self):

        localctx = BBxParser.FnEndContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_fnEnd)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 358
            self.match(BBxParser.END)
            self.state = 359
            self.match(BBxParser.EQ)
            self.state = 360
            self.expr(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrintListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def printItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.PrintItemContext)
            else:
                return self.getTypedRuleContext(BBxParser.PrintItemContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def getRuleIndex(self):
            return BBxParser.RULE_printList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintList" ):
                return visitor.visitPrintList(self)
            else:
                return visitor.visitChildren(self)




    def printList(self):

        localctx = BBxParser.PrintListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_printList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 362
            self.printItem()
            self.state = 369
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==75:
                self.state = 363
                self.match(BBxParser.COMMA)
                self.state = 365
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 32)) & ~0x3f) == 0 and ((1 << (_la - 32)) & 17944586802429953) != 0):
                    self.state = 364
                    self.printItem()


                self.state = 371
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrintItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)


        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)

        def mnemonic(self):
            return self.getTypedRuleContext(BBxParser.MnemonicContext,0)


        def atPos(self):
            return self.getTypedRuleContext(BBxParser.AtPosContext,0)


        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)

        def ALL(self):
            return self.getToken(BBxParser.ALL, 0)

        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)

        def STAR(self):
            return self.getToken(BBxParser.STAR, 0)

        def IOL(self):
            return self.getToken(BBxParser.IOL, 0)

        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)

        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def getRuleIndex(self):
            return BBxParser.RULE_printItem

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintItem" ):
                return visitor.visitPrintItem(self)
            else:
                return visitor.visitChildren(self)




    def printItem(self):

        localctx = BBxParser.PrintItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_printItem)
        self._la = 0 # Token type
        try:
            self.state = 387
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,41,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 372
                self.expr(0)
                self.state = 375
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==77:
                    self.state = 373
                    self.match(BBxParser.COLON)
                    self.state = 374
                    self.expr(0)


                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 377
                self.mnemonic()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 378
                self.atPos()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 379
                self.match(BBxParser.IDENT)
                self.state = 380
                self.match(BBxParser.LBRACK)
                self.state = 381
                self.match(BBxParser.ALL)
                self.state = 382
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 383
                self.match(BBxParser.STAR)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 384
                self.match(BBxParser.IOL)
                self.state = 385
                self.match(BBxParser.EQ)
                self.state = 386
                self.target()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MnemonicContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MNEMONIC(self):
            return self.getToken(BBxParser.MNEMONIC, 0)

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)

        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)


        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_mnemonic

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMnemonic" ):
                return visitor.visitMnemonic(self)
            else:
                return visitor.visitChildren(self)




    def mnemonic(self):

        localctx = BBxParser.MnemonicContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_mnemonic)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 389
            self.match(BBxParser.MNEMONIC)
            self.state = 394
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==71:
                self.state = 390
                self.match(BBxParser.LPAREN)
                self.state = 391
                self.exprList()
                self.state = 392
                self.match(BBxParser.RPAREN)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AtPosContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def AT(self):
            return self.getToken(BBxParser.AT, 0)

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)


        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_atPos

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtPos" ):
                return visitor.visitAtPos(self)
            else:
                return visitor.visitChildren(self)




    def atPos(self):

        localctx = BBxParser.AtPosContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_atPos)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 396
            self.match(BBxParser.AT)
            self.state = 397
            self.match(BBxParser.LPAREN)
            self.state = 398
            self.expr(0)
            self.state = 401
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==75:
                self.state = 399
                self.match(BBxParser.COMMA)
                self.state = 400
                self.expr(0)


            self.state = 403
            self.match(BBxParser.RPAREN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InputListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def inputItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.InputItemContext)
            else:
                return self.getTypedRuleContext(BBxParser.InputItemContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def getRuleIndex(self):
            return BBxParser.RULE_inputList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInputList" ):
                return visitor.visitInputList(self)
            else:
                return visitor.visitChildren(self)




    def inputList(self):

        localctx = BBxParser.InputListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_inputList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 405
            self.inputItem()
            self.state = 410
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==75:
                self.state = 406
                self.match(BBxParser.COMMA)
                self.state = 407
                self.inputItem()
                self.state = 412
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InputItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_inputItem

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class InVarContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def lvalue(self):
            return self.getTypedRuleContext(BBxParser.LvalueContext,0)

        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def verifyItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.VerifyItemContext)
            else:
                return self.getTypedRuleContext(BBxParser.VerifyItemContext,i)

        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInVar" ):
                return visitor.visitInVar(self)
            else:
                return visitor.visitChildren(self)


    class InAllContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)
        def ALL(self):
            return self.getToken(BBxParser.ALL, 0)
        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInAll" ):
                return visitor.visitInAll(self)
            else:
                return visitor.visitChildren(self)


    class InSkipContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STAR(self):
            return self.getToken(BBxParser.STAR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInSkip" ):
                return visitor.visitInSkip(self)
            else:
                return visitor.visitChildren(self)


    class InIolContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IOL(self):
            return self.getToken(BBxParser.IOL, 0)
        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInIol" ):
                return visitor.visitInIol(self)
            else:
                return visitor.visitChildren(self)


    class InMnemonicContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def mnemonic(self):
            return self.getTypedRuleContext(BBxParser.MnemonicContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInMnemonic" ):
                return visitor.visitInMnemonic(self)
            else:
                return visitor.visitChildren(self)


    class InAtContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def atPos(self):
            return self.getTypedRuleContext(BBxParser.AtPosContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInAt" ):
                return visitor.visitInAt(self)
            else:
                return visitor.visitChildren(self)


    class InTextContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STRING(self):
            return self.getToken(BBxParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInText" ):
                return visitor.visitInText(self)
            else:
                return visitor.visitChildren(self)



    def inputItem(self):

        localctx = BBxParser.InputItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_inputItem)
        self._la = 0 # Token type
        try:
            self.state = 439
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,47,self._ctx)
            if la_ == 1:
                localctx = BBxParser.InVarContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 413
                self.lvalue()
                self.state = 426
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==77:
                    self.state = 414
                    self.match(BBxParser.COLON)
                    self.state = 415
                    self.match(BBxParser.LPAREN)
                    self.state = 416
                    self.verifyItem()
                    self.state = 421
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while _la==75:
                        self.state = 417
                        self.match(BBxParser.COMMA)
                        self.state = 418
                        self.verifyItem()
                        self.state = 423
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)

                    self.state = 424
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 2:
                localctx = BBxParser.InAllContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 428
                self.match(BBxParser.IDENT)
                self.state = 429
                self.match(BBxParser.LBRACK)
                self.state = 430
                self.match(BBxParser.ALL)
                self.state = 431
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 3:
                localctx = BBxParser.InSkipContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 432
                self.match(BBxParser.STAR)
                pass

            elif la_ == 4:
                localctx = BBxParser.InIolContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 433
                self.match(BBxParser.IOL)
                self.state = 434
                self.match(BBxParser.EQ)
                self.state = 435
                self.target()
                pass

            elif la_ == 5:
                localctx = BBxParser.InMnemonicContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 436
                self.mnemonic()
                pass

            elif la_ == 6:
                localctx = BBxParser.InAtContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 437
                self.atPos()
                pass

            elif la_ == 7:
                localctx = BBxParser.InTextContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 438
                self.match(BBxParser.STRING)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VerifyItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_verifyItem

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class VerifyMatchContext(VerifyItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.VerifyItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)

        def STRING(self):
            return self.getToken(BBxParser.STRING, 0)
        def HEXSTRING(self):
            return self.getToken(BBxParser.HEXSTRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVerifyMatch" ):
                return visitor.visitVerifyMatch(self)
            else:
                return visitor.visitChildren(self)


    class VerifyLenContext(VerifyItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.VerifyItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVerifyLen" ):
                return visitor.visitVerifyLen(self)
            else:
                return visitor.visitChildren(self)


    class VerifyRangeContext(VerifyItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.VerifyItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVerifyRange" ):
                return visitor.visitVerifyRange(self)
            else:
                return visitor.visitChildren(self)



    def verifyItem(self):

        localctx = BBxParser.VerifyItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_verifyItem)
        self._la = 0 # Token type
        try:
            self.state = 451
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,48,self._ctx)
            if la_ == 1:
                localctx = BBxParser.VerifyMatchContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 441
                _la = self._input.LA(1)
                if not(_la==79 or _la==81):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 442
                self.match(BBxParser.EQ)
                self.state = 443
                self.target()
                pass

            elif la_ == 2:
                localctx = BBxParser.VerifyLenContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 444
                self.match(BBxParser.IDENT)
                self.state = 445
                self.match(BBxParser.EQ)
                self.state = 446
                self.expr(0)
                self.state = 447
                self.match(BBxParser.COMMA)
                self.state = 448
                self.expr(0)
                pass

            elif la_ == 3:
                localctx = BBxParser.VerifyRangeContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 450
                self.expr(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IoOptsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def ioOpt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.IoOptContext)
            else:
                return self.getTypedRuleContext(BBxParser.IoOptContext,i)


        def getRuleIndex(self):
            return BBxParser.RULE_ioOpts

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIoOpts" ):
                return visitor.visitIoOpts(self)
            else:
                return visitor.visitChildren(self)




    def ioOpts(self):

        localctx = BBxParser.IoOptsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_ioOpts)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 453
            self.match(BBxParser.LPAREN)
            self.state = 454
            self.expr(0)
            self.state = 459
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==75:
                self.state = 455
                self.match(BBxParser.COMMA)
                self.state = 456
                self.ioOpt()
                self.state = 461
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 462
            self.match(BBxParser.RPAREN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IoOptContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def END(self):
            return self.getToken(BBxParser.END, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_ioOpt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIoOpt" ):
                return visitor.visitIoOpt(self)
            else:
                return visitor.visitChildren(self)




    def ioOpt(self):

        localctx = BBxParser.IoOptContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_ioOpt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 464
            _la = self._input.LA(1)
            if not(_la==46 or _la==85):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 465
            self.match(BBxParser.EQ)
            self.state = 466
            self.expr(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LvalueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_lvalue

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class ArrayLvalueContext(LvalueContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.LvalueContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)
        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)

        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayLvalue" ):
                return visitor.visitArrayLvalue(self)
            else:
                return visitor.visitChildren(self)


    class SubstrLvalueContext(LvalueContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.LvalueContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSubstrLvalue" ):
                return visitor.visitSubstrLvalue(self)
            else:
                return visitor.visitChildren(self)


    class FieldLvalueContext(LvalueContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.LvalueContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FIELDREF(self):
            return self.getToken(BBxParser.FIELDREF, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldLvalue" ):
                return visitor.visitFieldLvalue(self)
            else:
                return visitor.visitChildren(self)


    class VarLvalueContext(LvalueContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.LvalueContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarLvalue" ):
                return visitor.visitVarLvalue(self)
            else:
                return visitor.visitChildren(self)



    def lvalue(self):

        localctx = BBxParser.LvalueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_lvalue)
        self._la = 0 # Token type
        try:
            self.state = 484
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,51,self._ctx)
            if la_ == 1:
                localctx = BBxParser.ArrayLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 468
                self.match(BBxParser.IDENT)
                self.state = 469
                self.match(BBxParser.LBRACK)
                self.state = 470
                self.exprList()
                self.state = 471
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 2:
                localctx = BBxParser.SubstrLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 473
                self.match(BBxParser.IDENT)
                self.state = 474
                self.match(BBxParser.LPAREN)
                self.state = 475
                self.expr(0)
                self.state = 478
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==75:
                    self.state = 476
                    self.match(BBxParser.COMMA)
                    self.state = 477
                    self.expr(0)


                self.state = 480
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 3:
                localctx = BBxParser.FieldLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 482
                self.match(BBxParser.FIELDREF)
                pass

            elif la_ == 4:
                localctx = BBxParser.VarLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 483
                self.match(BBxParser.IDENT)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LvalueListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def lvalue(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.LvalueContext)
            else:
                return self.getTypedRuleContext(BBxParser.LvalueContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def getRuleIndex(self):
            return BBxParser.RULE_lvalueList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLvalueList" ):
                return visitor.visitLvalueList(self)
            else:
                return visitor.visitChildren(self)




    def lvalueList(self):

        localctx = BBxParser.LvalueListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_lvalueList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 486
            self.lvalue()
            self.state = 491
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==75:
                self.state = 487
                self.match(BBxParser.COMMA)
                self.state = 488
                self.lvalue()
                self.state = 493
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DimRangeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)


        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_dimRange

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDimRange" ):
                return visitor.visitDimRange(self)
            else:
                return visitor.visitChildren(self)




    def dimRange(self):

        localctx = BBxParser.DimRangeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_dimRange)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 494
            self.expr(0)
            self.state = 497
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==77:
                self.state = 495
                self.match(BBxParser.COLON)
                self.state = 496
                self.expr(0)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DimItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_dimItem

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class DimArrayContext(DimItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.DimItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)
        def dimRange(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.DimRangeContext)
            else:
                return self.getTypedRuleContext(BBxParser.DimRangeContext,i)

        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)
        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDimArray" ):
                return visitor.visitDimArray(self)
            else:
                return visitor.visitChildren(self)


    class DimStringContext(DimItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.DimItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDimString" ):
                return visitor.visitDimString(self)
            else:
                return visitor.visitChildren(self)


    class DimTemplateContext(DimItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.DimItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDimTemplate" ):
                return visitor.visitDimTemplate(self)
            else:
                return visitor.visitChildren(self)



    def dimItem(self):

        localctx = BBxParser.DimItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_dimItem)
        self._la = 0 # Token type
        try:
            self.state = 532
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,58,self._ctx)
            if la_ == 1:
                localctx = BBxParser.DimArrayContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 499
                self.match(BBxParser.IDENT)
                self.state = 500
                self.match(BBxParser.LBRACK)
                self.state = 501
                self.dimRange()
                self.state = 506
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==75:
                    self.state = 502
                    self.match(BBxParser.COMMA)
                    self.state = 503
                    self.dimRange()
                    self.state = 508
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 509
                self.match(BBxParser.RBRACK)
                self.state = 518
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==71:
                    self.state = 510
                    self.match(BBxParser.LPAREN)
                    self.state = 511
                    self.expr(0)
                    self.state = 514
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==75:
                        self.state = 512
                        self.match(BBxParser.COMMA)
                        self.state = 513
                        self.expr(0)


                    self.state = 516
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 2:
                localctx = BBxParser.DimStringContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 520
                self.match(BBxParser.IDENT)
                self.state = 521
                self.match(BBxParser.LPAREN)
                self.state = 522
                self.expr(0)
                self.state = 525
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==75:
                    self.state = 523
                    self.match(BBxParser.COMMA)
                    self.state = 524
                    self.expr(0)


                self.state = 527
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 3:
                localctx = BBxParser.DimTemplateContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 529
                self.match(BBxParser.IDENT)
                self.state = 530
                self.match(BBxParser.COLON)
                self.state = 531
                self.expr(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class UnaryExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def PLUS(self):
            return self.getToken(BBxParser.PLUS, 0)
        def MINUS(self):
            return self.getToken(BBxParser.MINUS, 0)
        def BANG(self):
            return self.getToken(BBxParser.BANG, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnaryExpr" ):
                return visitor.visitUnaryExpr(self)
            else:
                return visitor.visitChildren(self)


    class PrimaryExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def primary(self):
            return self.getTypedRuleContext(BBxParser.PrimaryContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrimaryExpr" ):
                return visitor.visitPrimaryExpr(self)
            else:
                return visitor.visitChildren(self)


    class PowExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def POW(self):
            return self.getToken(BBxParser.POW, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPowExpr" ):
                return visitor.visitPowExpr(self)
            else:
                return visitor.visitChildren(self)


    class MulExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def STAR(self):
            return self.getToken(BBxParser.STAR, 0)
        def SLASH(self):
            return self.getToken(BBxParser.SLASH, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulExpr" ):
                return visitor.visitMulExpr(self)
            else:
                return visitor.visitChildren(self)


    class AddExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def PLUS(self):
            return self.getToken(BBxParser.PLUS, 0)
        def MINUS(self):
            return self.getToken(BBxParser.MINUS, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddExpr" ):
                return visitor.visitAddExpr(self)
            else:
                return visitor.visitChildren(self)


    class CmpExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def LT(self):
            return self.getToken(BBxParser.LT, 0)
        def LE(self):
            return self.getToken(BBxParser.LE, 0)
        def GT(self):
            return self.getToken(BBxParser.GT, 0)
        def GE(self):
            return self.getToken(BBxParser.GE, 0)
        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def NE(self):
            return self.getToken(BBxParser.NE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCmpExpr" ):
                return visitor.visitCmpExpr(self)
            else:
                return visitor.visitChildren(self)


    class LogicExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def AND(self):
            return self.getToken(BBxParser.AND, 0)
        def OR(self):
            return self.getToken(BBxParser.OR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLogicExpr" ):
                return visitor.visitLogicExpr(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = BBxParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 56
        self.enterRecursionRule(localctx, 56, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 538
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [60, 63, 64]:
                localctx = BBxParser.UnaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 535
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(((((_la - 60)) & ~0x3f) == 0 and ((1 << (_la - 60)) & 25) != 0)):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 536
                self.expr(7)
                pass
            elif token in [57, 71, 78, 79, 81, 83, 84, 85]:
                localctx = BBxParser.PrimaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 537
                self.primary()
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 557
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,61,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 555
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,60,self._ctx)
                    if la_ == 1:
                        localctx = BBxParser.PowExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 540
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 541
                        self.match(BBxParser.POW)
                        self.state = 542
                        self.expr(7)
                        pass

                    elif la_ == 2:
                        localctx = BBxParser.MulExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 543
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 544
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==61 or _la==62):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 545
                        self.expr(6)
                        pass

                    elif la_ == 3:
                        localctx = BBxParser.AddExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 546
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 547
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==63 or _la==64):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 548
                        self.expr(5)
                        pass

                    elif la_ == 4:
                        localctx = BBxParser.CmpExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 549
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 550
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(((((_la - 65)) & ~0x3f) == 0 and ((1 << (_la - 65)) & 63) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 551
                        self.expr(4)
                        pass

                    elif la_ == 5:
                        localctx = BBxParser.LogicExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 552
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 553
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==57 or _la==58):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 554
                        self.expr(3)
                        pass

             
                self.state = 559
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,61,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class PrimaryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_primary

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class NumberLitContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NUMBER(self):
            return self.getToken(BBxParser.NUMBER, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumberLit" ):
                return visitor.visitNumberLit(self)
            else:
                return visitor.visitChildren(self)


    class StringLitContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STRING(self):
            return self.getToken(BBxParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStringLit" ):
                return visitor.visitStringLit(self)
            else:
                return visitor.visitChildren(self)


    class HexLitContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def HEXSTRING(self):
            return self.getToken(BBxParser.HEXSTRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitHexLit" ):
                return visitor.visitHexLit(self)
            else:
                return visitor.visitChildren(self)


    class MaskCallContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)
        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMaskCall" ):
                return visitor.visitMaskCall(self)
            else:
                return visitor.visitChildren(self)


    class UserFnCallContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FNNAME(self):
            return self.getToken(BBxParser.FNNAME, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUserFnCall" ):
                return visitor.visitUserFnCall(self)
            else:
                return visitor.visitChildren(self)


    class CallOrSubstrContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def AND(self):
            return self.getToken(BBxParser.AND, 0)
        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)

        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)
        def fnEnd(self):
            return self.getTypedRuleContext(BBxParser.FnEndContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCallOrSubstr" ):
                return visitor.visitCallOrSubstr(self)
            else:
                return visitor.visitChildren(self)


    class ArrayElemContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)
        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)

        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayElem" ):
                return visitor.visitArrayElem(self)
            else:
                return visitor.visitChildren(self)


    class FieldRefContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FIELDREF(self):
            return self.getToken(BBxParser.FIELDREF, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldRef" ):
                return visitor.visitFieldRef(self)
            else:
                return visitor.visitChildren(self)


    class VariableContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVariable" ):
                return visitor.visitVariable(self)
            else:
                return visitor.visitChildren(self)


    class ParensContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParens" ):
                return visitor.visitParens(self)
            else:
                return visitor.visitChildren(self)



    def primary(self):

        localctx = BBxParser.PrimaryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 58, self.RULE_primary)
        self._la = 0 # Token type
        try:
            self.state = 603
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,67,self._ctx)
            if la_ == 1:
                localctx = BBxParser.NumberLitContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 560
                self.match(BBxParser.NUMBER)
                pass

            elif la_ == 2:
                localctx = BBxParser.StringLitContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 561
                self.match(BBxParser.STRING)
                pass

            elif la_ == 3:
                localctx = BBxParser.HexLitContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 562
                self.match(BBxParser.HEXSTRING)
                pass

            elif la_ == 4:
                localctx = BBxParser.MaskCallContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 563
                self.match(BBxParser.IDENT)
                self.state = 564
                self.match(BBxParser.LPAREN)
                self.state = 565
                self.expr(0)
                self.state = 568
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==75:
                    self.state = 566
                    self.match(BBxParser.COMMA)
                    self.state = 567
                    self.expr(0)


                self.state = 570
                self.match(BBxParser.COLON)
                self.state = 571
                self.expr(0)
                self.state = 572
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 5:
                localctx = BBxParser.UserFnCallContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 574
                self.match(BBxParser.FNNAME)
                self.state = 580
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,64,self._ctx)
                if la_ == 1:
                    self.state = 575
                    self.match(BBxParser.LPAREN)
                    self.state = 577
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if ((((_la - 57)) & ~0x3f) == 0 and ((1 << (_la - 57)) & 492847305) != 0):
                        self.state = 576
                        self.exprList()


                    self.state = 579
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 6:
                localctx = BBxParser.CallOrSubstrContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 582
                _la = self._input.LA(1)
                if not(_la==57 or _la==85):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 583
                self.match(BBxParser.LPAREN)
                self.state = 585
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 57)) & ~0x3f) == 0 and ((1 << (_la - 57)) & 492847305) != 0):
                    self.state = 584
                    self.exprList()


                self.state = 589
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==75:
                    self.state = 587
                    self.match(BBxParser.COMMA)
                    self.state = 588
                    self.fnEnd()


                self.state = 591
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 7:
                localctx = BBxParser.ArrayElemContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 592
                self.match(BBxParser.IDENT)
                self.state = 593
                self.match(BBxParser.LBRACK)
                self.state = 594
                self.exprList()
                self.state = 595
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 8:
                localctx = BBxParser.FieldRefContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 597
                self.match(BBxParser.FIELDREF)
                pass

            elif la_ == 9:
                localctx = BBxParser.VariableContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 598
                self.match(BBxParser.IDENT)
                pass

            elif la_ == 10:
                localctx = BBxParser.ParensContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 599
                self.match(BBxParser.LPAREN)
                self.state = 600
                self.expr(0)
                self.state = 601
                self.match(BBxParser.RPAREN)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[28] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 6)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 2)
         




