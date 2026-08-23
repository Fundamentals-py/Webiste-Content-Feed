problems: [
                        {
                            id: 'count-digits', title: 'Count all Digits of a Number', diff: 'easy',
                            desc: 'You are given an integer <strong>n</strong>. You need to <strong>return</strong> the <strong>number of digits</strong> in the number.',
                            note: 'The number will have <strong>no leading zeroes</strong>, except when the number is <strong>0</strong> itself.',
                            examples: [{ in: 'n = 4', out: '1', exp: 'Only 1 digit in 4.' }, { in: 'n = 14', out: '2', exp: '2 digits in 14.' }],
                            testCases: [{ label: 'N', value: '4' }, { label: 'N', value: '14' }],
                            hiddenCases: [{ input: '234', expected: '3' }, { input: '1000', expected: '4' }, { input: '0', expected: '1' }],
                            tryOptions: [{ val: '9', label: '9' }, { val: '6', label: '6' }, { val: '3', label: '3' }, { val: '2', label: '2' }],
                            tryCorrect: '3', tryInput: 'n = 234',
                            defaultCode: {
                                '54': '#include<bits/stdc++.h>\nusing namespace std;\n\nint countDigit(int n) {\n    // Write your logic here\n    \n}\n',
                                '50': '#include<stdio.h>\n\nint countDigit(int n) {\n    // Write your logic here\n    \n}\n',
                                '62': 'public class Main {\n    public static int countDigit(int n) {\n        // Write your logic here\n        return 0;\n    }\n}',
                                '71': 'def countDigit(n):\n    # Write your logic here\n    pass\n',
                                '63': 'function countDigit(n) {\n    // Write your logic here\n}\n'
                            },
                            runnerTemplate: {
                                '54': '#include<bits/stdc++.h>\nusing namespace std;\n{{USER_CODE}}\nint main(){\n    int n; cin>>n;\n    cout<<countDigit(n)<<endl;\n    return 0;\n}',
                                '50': '#include<stdio.h>\n{{USER_CODE}}\nint main(){\n    int n; scanf("%d",&n);\n    printf("%d\\n",countDigit(n));\n    return 0;\n}',
                                '62': 'import java.util.Scanner;\npublic class Main {\n    public static int countDigit(int n) {\n        // Write your logic here\n        return 0;\n    }\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        System.out.println(countDigit(n));\n    }\n}',
                                '71': '{{USER_CODE}}\nn=int(input())\nprint(countDigit(n))',
                                '63': '{{USER_CODE}}\nconst n=parseInt(require("fs").readFileSync("/dev/stdin","utf8").trim());\nconsole.log(countDigit(n));'
                            }
                        },
                        {
                            id: 'palindrome', title: 'Palindrome Number', diff: 'easy',
                            desc: 'Given an integer <strong>n</strong>, return <strong>true</strong> if palindrome, <strong>false</strong> otherwise.',
                            examples: [{ in: '121', out: 'true', exp: 'Reads same both ways.' }, { in: '10', out: 'false', exp: 'Not palindrome.' }],
                            testCases: [{ label: 'N', value: '121' }, { label: 'N', value: '10' }],
                            hiddenCases: [{ input: '1221', expected: 'true' }, { input: '12321', expected: 'true' }, { input: '123', expected: 'false' }],
                            tryOptions: [{ val: 'true', label: 'true' }, { val: 'false', label: 'false' }],
                            tryCorrect: 'true', tryInput: 'n = 121',
                            defaultCode: {
                                '54': '#include<bits/stdc++.h>\nusing namespace std;\n\nbool isPalindrome(int n) {\n    // Write your logic here\n    \n}\n',
                                '50': '#include<stdio.h>\n\nint isPalindrome(int n) {\n    // Return 1 for true, 0 for false\n    \n}\n',
                                '62': 'public class Main {\n    public static boolean isPalindrome(int n) {\n        // Write your logic here\n        return false;\n    }\n}',
                                '71': 'def isPalindrome(n):\n    # Write your logic here\n    pass\n',
                                '63': 'function isPalindrome(n) {\n    // Write your logic here\n}\n'
                            },
                            runnerTemplate: {
                                '54': '#include<bits/stdc++.h>\nusing namespace std;\n{{USER_CODE}}\nint main(){\n    int n; cin>>n;\n    cout<<(isPalindrome(n)?"true":"false")<<endl;\n    return 0;\n}',
                                '50': '#include<stdio.h>\n{{USER_CODE}}\nint main(){\n    int n; scanf("%d",&n);\n    printf("%s\\n",isPalindrome(n)?"true":"false");\n    return 0;\n}',
                                '62': 'import java.util.Scanner;\npublic class Main {\n    public static boolean isPalindrome(int n) {\n        // Write your logic here\n        return false;\n    }\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        System.out.println(isPalindrome(n));\n    }\n}',
                                '71': '{{USER_CODE}}\nn=int(input())\nr=isPalindrome(n)\nprint("true" if r else "false")',
                                '63': '{{USER_CODE}}\nconst n=parseInt(require("fs").readFileSync("/dev/stdin","utf8").trim());\nconsole.log(isPalindrome(n)?"true":"false");'
                            }
                        },
                        {
                            id: 'prime', title: 'Check for Prime Number', diff: 'easy',
                            desc: 'Given an integer <strong>n</strong>, return <strong>true</strong> if n is prime.',
                            examples: [{ in: '7', out: 'true', exp: '7 is prime.' }, { in: '4', out: 'false', exp: '4 = 2×2' }],
                            testCases: [{ label: 'N', value: '7' }, { label: 'N', value: '4' }],
                            hiddenCases: [{ input: '97', expected: 'true' }, { input: '100', expected: 'false' }, { input: '2', expected: 'true' }],
                            tryOptions: [{ val: 'true', label: 'true' }, { val: 'false', label: 'false' }],
                            tryCorrect: 'true', tryInput: 'n = 7',
                            defaultCode: {
                                '54': '#include<bits/stdc++.h>\nusing namespace std;\n\nbool isPrime(int n) {\n    // Write your logic here\n    \n}\n',
                                '50': '#include<stdio.h>\n\nint isPrime(int n) {\n    // Return 1 for true, 0 for false\n    \n}\n',
                                '62': 'public class Main {\n    public static boolean isPrime(int n) {\n        // Write your logic here\n        return false;\n    }\n}',
                                '71': 'def isPrime(n):\n    # Write your logic here\n    pass\n',
                                '63': 'function isPrime(n) {\n    // Write your logic here\n}\n'
                            },
                            runnerTemplate: {
                                '54': '#include<bits/stdc++.h>\nusing namespace std;\n{{USER_CODE}}\nint main(){\n    int n; cin>>n;\n    cout<<(isPrime(n)?"true":"false")<<endl;\n    return 0;\n}',
                                '50': '#include<stdio.h>\n{{USER_CODE}}\nint main(){\n    int n; scanf("%d",&n);\n    printf("%s\\n",isPrime(n)?"true":"false");\n    return 0;\n}',
                                '62': 'import java.util.Scanner;\npublic class Main {\n    public static boolean isPrime(int n) {\n        // Write your logic here\n        return false;\n    }\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        System.out.println(isPrime(n));\n    }\n}',
                                '71': '{{USER_CODE}}\nn=int(input())\nr=isPrime(n)\nprint("true" if r else "false")',
                                '63': '{{USER_CODE}}\nconst n=parseInt(require("fs").readFileSync("/dev/stdin","utf8").trim());\nconsole.log(isPrime(n)?"true":"false");'
                            }
                        },
                        {
                            id: 'factorial', title: 'Factorial of a given number', diff: 'easy',
                            desc: 'Given an integer <strong>n</strong>, return the <strong>factorial</strong> of n (n!).',
                            examples: [{ in: '5', out: '120', exp: '5×4×3×2×1=120' }, { in: '0', out: '1', exp: '0!=1' }],
                            testCases: [{ label: 'N', value: '5' }, { label: 'N', value: '0' }],
                            hiddenCases: [{ input: '10', expected: '3628800' }, { input: '1', expected: '1' }, { input: '7', expected: '5040' }],
                            tryOptions: [{ val: '120', label: '120' }, { val: '24', label: '24' }, { val: '60', label: '60' }],
                            tryCorrect: '120', tryInput: 'n = 5',
                            defaultCode: {
                                '54': '#include<bits/stdc++.h>\nusing namespace std;\n\nlong long factorial(int n) {\n    // Write your logic here\n    \n}\n',
                                '50': '#include<stdio.h>\n\nlong long factorial(int n) {\n    // Write your logic here\n    \n}\n',
                                '62': 'public class Main {\n    public static long factorial(int n) {\n        // Write your logic here\n        return 0;\n    }\n}',
                                '71': 'def factorial(n):\n    # Write your logic here\n    pass\n',
                                '63': 'function factorial(n) {\n    // Write your logic here\n}\n'
                            },
                            runnerTemplate: {
                                '54': '#include<bits/stdc++.h>\nusing namespace std;\n{{USER_CODE}}\nint main(){\n    int n; cin>>n;\n    cout<<factorial(n)<<endl;\n    return 0;\n}',
                                '50': '#include<stdio.h>\n{{USER_CODE}}\nint main(){\n    int n; scanf("%d",&n);\n    printf("%lld\\n",factorial(n));\n    return 0;\n}',
                                '62': 'import java.util.Scanner;\npublic class Main {\n    public static long factorial(int n) {\n        // Write your logic here\n        return 0;\n    }\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        System.out.println(factorial(n));\n    }\n}',
                                '71': '{{USER_CODE}}\nn=int(input())\nprint(factorial(n))',
                                '63': '{{USER_CODE}}\nconst n=parseInt(require("fs").readFileSync("/dev/stdin","utf8").trim());\nconsole.log(String(factorial(n)));'
                            }
                        }
                    ]