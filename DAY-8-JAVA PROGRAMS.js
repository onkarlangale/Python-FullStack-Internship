// ============================================================================
// Day 8: JavaScript Fundamentals - Practice Programs
// Author: Onkar Sachin Langale
// ============================================================================

"use strict";

// ----------------------------------------------------------------------------
// Task 1: Programs Using Conditional Statements and Loops
// ----------------------------------------------------------------------------

// 1.1 Check Even or Odd Number (if / else)
function checkEvenOrOdd(number) {
  if (number % 2 === 0) {
    return `${number} is Even`;
  } else {
    return `${number} is Odd`;
  }
}

// 1.2 Grade Classification (if / else if / else)
function classifyGrade(marks) {
  if (marks >= 90) {
    return "Grade A+";
  } else if (marks >= 75) {
    return "Grade A";
  } else if (marks >= 60) {
    return "Grade B";
  } else if (marks >= 40) {
    return "Grade C";
  } else {
    return "Fail";
  }
}

// 1.3 Day of Week Lookup (switch)
function getDayName(dayNumber) {
  switch (dayNumber) {
    case 1:
      return "Monday";
    case 2:
      return "Tuesday";
    case 3:
      return "Wednesday";
    case 4:
      return "Thursday";
    case 5:
      return "Friday";
    case 6:
      return "Saturday";
    case 7:
      return "Sunday";
    default:
      return "Invalid Day";
  }
}

// 1.4 Multiplication Table (for loop)
function getMultiplicationTable(num) {
  const table = [];
  for (let i = 1; i <= 10; i++) {
    table.push(`${num} x ${i} = ${num * i}`);
  }
  return table;
}

// 1.5 Sum of First N Natural Numbers (while loop)
function sumNaturalNumbers(n) {
  let sum = 0;
  let current = 1;
  while (current <= n) {
    sum += current;
    current++;
  }
  return sum;
}

console.log("--- Task 1: Conditions & Loops ---");
console.log(checkEvenOrOdd(14));
console.log(checkEvenOrOdd(23));
console.log("Marks 85 ->", classifyGrade(85));
console.log("Day 4 ->", getDayName(4));
console.log("Table of 5:", getMultiplicationTable(5).join(" | "));
console.log("Sum (1 to 10):", sumNaturalNumbers(10));


// ----------------------------------------------------------------------------
// Task 2: Functions for Basic Calculations
// ----------------------------------------------------------------------------

function addNumbers(a, b) {
  return a + b;
}

function subtractNumbers(a, b) {
  return a - b;
}

const multiplyNumbers = (a, b) => a * b;

const divideNumbers = (a, b) => {
  if (b === 0) {
    return "Error: Division by zero";
  }
  return a / b;
};

function calculatePercentage(obtainedMarks, totalMarks) {
  if (totalMarks === 0) {
    return 0;
  }
  return Number(((obtainedMarks / totalMarks) * 100).toFixed(2));
}

function calculateSimpleInterest(principal, rate, timeYears) {
  return (principal * rate * timeYears) / 100;
}

console.log("
--- Task 2: Basic Calculation Functions ---");
console.log("Addition (20 + 10):", addNumbers(20, 10));
console.log("Subtraction (20 - 10):", subtractNumbers(20, 10));
console.log("Multiplication (6 * 7):", multiplyNumbers(6, 7));
console.log("Division (45 / 5):", divideNumbers(45, 5));
console.log("Percentage (422 / 500):", calculatePercentage(422, 500) + "%");
console.log("Simple Interest (10000, 8%, 2 yrs):", calculateSimpleInterest(10000, 8, 2));


// ----------------------------------------------------------------------------
// Task 3: Array Operations
// ----------------------------------------------------------------------------

console.log("
--- Task 3: Array Operations ---");
const scores = [72, 85, 90, 64, 78];
console.log("Initial Array:", scores);

scores.push(95);           // Add element at end
console.log("After push(95):", scores);

const poppedScore = scores.pop(); // Remove last element
console.log("Popped Element:", poppedScore, "| After pop():", scores);

scores.unshift(68);        // Add element at start
console.log("After unshift(68):", scores);

const shiftedScore = scores.shift(); // Remove first element
console.log("Shifted Element:", shiftedScore, "| After shift():", scores);

console.log("Contains 90?:", scores.includes(90));
console.log("Index of 78:", scores.indexOf(78));

const updatedScores = scores.map((score) => score + 5);
const highScores = scores.filter((score) => score >= 80);
const totalScore = scores.reduce((acc, val) => acc + val, 0);

console.log("Scores + 5 (map):", updatedScores);
console.log("Scores >= 80 (filter):", highScores);
console.log("Total Score (reduce):", totalScore);


// ----------------------------------------------------------------------------
// Task 4: Create and Access Object Properties
// ----------------------------------------------------------------------------

console.log("
--- Task 4: Create & Access Object Properties ---");
const student = {
  rollNo: 101,
  name: "Onkar Sachin Langale",
  course: "BCS",
  semester: 3,
  subjects: ["Python", "HTML", "CSS", "JavaScript"],
  details: function () {
    return `${this.name} (Roll: ${this.rollNo}, Course: ${this.course})`;
  }
};

// Accessing properties using dot notation and bracket notation
console.log("Student Name (dot notation):", student.name);
console.log("Course (bracket notation):", student["course"]);
console.log("Second Subject:", student.subjects[1]);

// Updating and adding properties
student.semester = 4;
student.city = "Solapur";

console.log("Updated Semester:", student.semester);
console.log("Added City:", student.city);
console.log("Object Keys:", Object.keys(student));
console.log("Student Summary:", student.details());


// ----------------------------------------------------------------------------
// Task 5: Basic Problem-Solving Programs
// ----------------------------------------------------------------------------

// 5.1 Factorial of a Number
function findFactorial(n) {
  if (n < 0) return null;
  let fact = 1;
  for (let i = 2; i <= n; i++) {
    fact *= i;
  }
  return fact;
}

// 5.2 Check Prime Number
function isPrimeNumber(num) {
  if (num <= 1) return false;
  for (let i = 2; i * i <= num; i++) {
    if (num % i === 0) return false;
  }
  return true;
}

// 5.3 Reverse a String
function reverseText(text) {
  return text.split("").reverse().join("");
}

// 5.4 Find Largest Number in an Array
function findLargestNumber(arr) {
  if (arr.length === 0) return null;
  let largest = arr[0];
  for (let i = 1; i < arr.length; i++) {
    if (arr[i] > largest) {
      largest = arr[i];
    }
  }
  return largest;
}

console.log("
--- Task 5: Basic Problem-Solving Programs ---");
console.log("Factorial of 6:", findFactorial(6));
console.log("Is 17 Prime?:", isPrimeNumber(17));
console.log("Is 18 Prime?:", isPrimeNumber(18));
console.log("Reversed 'JavaScript':", reverseText("JavaScript"));
console.log("Largest in [23, 89, 45, 99, 12]:", findLargestNumber([23, 89, 45, 99, 12]));
