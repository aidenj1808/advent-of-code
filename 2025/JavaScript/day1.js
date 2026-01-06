const fs = require('fs');
const content = fs.readFileSync('inputs/in1.txt', 'utf8');
const lines = content.split(/\r?\n/);

let part1 = 0;
let part2 = 0;
let dial = 50;
for (const line of lines) {
    let direction = line[0];
    let distance = parseInt(line.slice(1));
    for (let x = 0; x < distance; x++) {
        if (direction === 'L') {
            dial = (dial - 1) % 100;
        } else {
            dial = (dial + 1) % 100;
        }

        if (dial === 0) {
            part2 += 1;
        }
    }

    if (dial === 0) {
        part1 += 1;
    }
}

console.log('The answer to part 1 is', part1)
console.log('The answer to part 2 is', part2)

