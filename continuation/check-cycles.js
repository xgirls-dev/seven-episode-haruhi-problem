"use strict";

// Classify dense simple cycles by period.
// Usage: node check-cycles.js FIRST_PERIOD LAST_PERIOD [MIN_SCORE] [LONGEST_RUN|--relay WORD]
const firstPeriod = Number(process.argv[2]);
const lastPeriod = Number(process.argv[3]);
const minScore = Number(process.argv[4] ?? 1);
const relay = process.argv[5] === "--relay" ? process.argv[6] : null;
const onlyRun = process.argv[5] === undefined || relay ? null : Number(process.argv[5]);
if (!Number.isInteger(firstPeriod) || firstPeriod < 7 ||
    !Number.isInteger(lastPeriod) || lastPeriod < firstPeriod || lastPeriod > 858 ||
    !Number.isInteger(minScore) || minScore < -34 ||
    (onlyRun !== null && (!Number.isInteger(onlyRun) || onlyRun < 0 || onlyRun > 5))) {
    throw new Error("Expected 7 <= FIRST_PERIOD <= LAST_PERIOD <= 858 and MIN_SCORE >= -34");
}

const base = 7;
const stateCount = base ** 6;
const mod = base ** 5;
const none = 30000;
function encode(digits) {
    return digits.reduce((code, digit) => code * base + digit, 0);
}
const start = encode([0, 1, 2, 3, 4, 5]);
const rotationClass = new Int16Array(stateCount).fill(-1);
let classCount = 0;
function assignClasses(digits, available) {
    if (available === 0) {
        for (let i = 0; i < 7; ++i) {
            let state = 0;
            for (let j = 0; j < 6; ++j) state = base * state + digits[(i + j) % 7];
            if (rotationClass[state] >= 0) throw new Error("Duplicate state");
            rotationClass[state] = classCount;
        }
        ++classCount;
        return;
    }
    for (let digit = 1; digit < 7; ++digit) {
        const bit = 1 << digit;
        if (!(available & bit)) continue;
        digits.push(digit);
        assignClasses(digits, available ^ bit);
        digits.pop();
    }
}
assignClasses([0], 126);
if (classCount !== 720) throw new Error("Expected 720 classes");

const nextBase = new Int32Array(stateCount);
const cost = new Uint8Array(stateCount * base);
const cheapDigit = new Int8Array(stateCount).fill(-1);
for (let state = 0; state < stateCount; ++state) {
    const row = nextBase[state] = state % mod * base;
    if (rotationClass[state] >= 0) cheapDigit[state] = Math.floor(state / mod);
    for (let digit = 0; digit < base; ++digit) {
        const cls = rotationClass[row + digit];
        cost[state * base + digit] = Number(cls < 0 || cls === rotationClass[state]);
    }
}

// A simple cycle of period > 6 cannot consist entirely of source-first
// rotations of six distinct letters. Start a longest run of such arcs at
// 123456. Its preceding arc is non-cheap. The paths used for the return
// bound avoid all anchored prefix states and obey the maximum cheap run.
const distinctRank = new Int16Array(stateCount).fill(-1);
let distinctCount = 0;
for (let state = 0; state < stateCount; ++state) {
    if (rotationClass[state] >= 0) distinctRank[state] = distinctCount++;
}

function tailIndex(state, run) {
    return run === 0 ? state : stateCount + (run - 1) * distinctCount + distinctRank[state];
}

function returnCosts(longest, prefixStates, prefixClasses, closeStart, forbiddenClasses) {
    const size = stateCount + longest * distinctCount;
    const terminal = new Int16Array(size).fill(none);
    const arrivalCost = cost.slice();
    for (let state = 0; state < stateCount; ++state) {
        const closingDigit = closeStart - nextBase[state];
        if (0 <= closingDigit && closingDigit < base && closingDigit !== cheapDigit[state]) {
            terminal[state] = 0;
            if (distinctRank[state] >= 0) {
                for (let run = 1; run <= longest; ++run) terminal[tailIndex(state, run)] = 0;
            }
        }
        for (let digit = 0; digit < base; ++digit) {
            const next = nextBase[state] + digit;
            const cls = rotationClass[next];
            if (prefixStates[next] || forbiddenClasses?.[cls]) arrivalCost[state * base + digit] = 255;
            else if (prefixClasses[cls]) arrivalCost[state * base + digit] = 1;
        }
    }
    const back = [null, terminal];
    for (let steps = 2; steps <= lastPeriod; ++steps) {
        const previous = back[steps - 1];
        const row = new Int16Array(size);
        for (let state = 0; state < stateCount; ++state) {
            let best = none;
            const next = nextBase[state];
            const cheap = cheapDigit[state];
            for (let digit = 0; digit < base; ++digit) {
                if (digit === cheap) continue;
                const weight = arrivalCost[state * base + digit];
                if (weight === 255) continue;
                best = Math.min(best, weight + previous[next + digit]);
            }
            row[state] = best;
            if (cheap < 0 || longest === 0) continue;
            row[tailIndex(state, longest)] = best;
            const weight = arrivalCost[state * base + cheap];
            for (let run = 0; run < longest; ++run) {
                row[tailIndex(state, run)] = weight === 255 ? best :
                    Math.min(best, weight + previous[tailIndex(next + cheap, run + 1)]);
            }
        }
        back.push(row);
    }
    return back;
}

function normalize(word) {
    let best = null;
    for (let i = 0; i < word.length; ++i) {
        const rotated = word.slice(i).concat(word.slice(0, i));
        const names = new Map();
        let normalized = "";
        for (const digit of rotated) {
            if (!names.has(digit)) names.set(digit, names.size + 1);
            normalized += names.get(digit);
        }
        if (best === null || normalized < best) best = normalized;
    }
    return best;
}

function searchPeriod(period, longest, anchor, anchorEnd, back, used, visited, result, forbiddenClasses) {
    // score = 6 * distinctClasses - 5 * period
    const maxLosses = Math.floor((period - minScore) / 6);
    const word = anchor.slice();

    function extend(state, depth, losses, run) {
        ++result.nodes;
        const remaining = period - depth;
        if (remaining === 1) {
            if (back[1][state] !== 0) return;
            ++result.raw;
            const cyclicWord = word.slice(0, period);
            const key = normalize(cyclicWord);
            result.found.set(key, period - 6 * losses);
            return;
        }
        const tail = back[remaining - 1];
        const next = nextBase[state];
        const cheap = cheapDigit[state];
        for (let digit = 0; digit < base; ++digit) {
            const isCheap = digit === cheap;
            if (isCheap && run === longest) continue;
            const successor = next + digit;
            if (used[successor]) continue;
            const cls = rotationClass[successor];
            if (forbiddenClasses?.[cls]) continue;
            const loss = cls < 0 || visited[cls];
            const nextLosses = losses + Number(loss);
            const nextRun = isCheap ? run + 1 : 0;
            if (nextLosses + tail[tailIndex(successor, nextRun)] > maxLosses) continue;

            used[successor] = 1;
            if (!loss) visited[cls] = 1;
            word.push(digit);
            extend(successor, depth + 1, nextLosses, nextRun);
            word.pop();
            if (!loss) visited[cls] = 0;
            used[successor] = 0;
        }
    }

    const anchorDepth = anchor.length - 6;
    const initialLosses = Number(rotationClass[anchorEnd] < 0);
    if (initialLosses + back[period - anchorDepth][tailIndex(anchorEnd, anchorDepth)] <= maxLosses) {
        extend(anchorEnd, anchorDepth, initialLosses, anchorDepth);
    }
}

const byPeriod = Array.from({length: lastPeriod + 1}, () => ({nodes: 0, raw: 0, found: new Map()}));
function auditWithAnchor(longest) {
    const anchor = [0, 1, 2, 3, 4, 5];
    const used = new Uint8Array(stateCount);
    const visited = new Uint8Array(classCount);
    used[start] = visited[rotationClass[start]] = 1;
    let anchorEnd = start;
    for (let i = 0; i < longest; ++i) {
        const digit = cheapDigit[anchorEnd];
        anchor.push(digit);
        anchorEnd = nextBase[anchorEnd] + digit;
        if (used[anchorEnd] || visited[rotationClass[anchorEnd]]) {
            throw new Error("Expected a simple, class-distinct anchor");
        }
        used[anchorEnd] = visited[rotationClass[anchorEnd]] = 1;
    }
    const back = returnCosts(longest, used, visited, start);
    for (let period = firstPeriod; period <= lastPeriod; ++period) {
        searchPeriod(period, longest, anchor, anchorEnd, back, used, visited, byPeriod[period]);
    }
    console.error("Completed longest cheap run", longest);
}

function auditRelay(word) {
    if (!/^[1-7]{7,858}$/.test(word)) throw new Error("Expected a cyclic word over 1 through 7");
    const cycle = Array.from(word + word, digit => Number(digit) - 1);
    const states = Array.from({length: word.length}, (_, i) => cycle.slice(i, i + 6));
    const forbiddenClasses = new Uint8Array(classCount);
    for (const digits of states) {
        const cls = rotationClass[encode(digits)];
        if (cls >= 0) forbiddenClasses[cls] = 1;
    }
    for (const anchor of states) {
        const anchorEnd = encode(anchor);
        if (rotationClass[anchorEnd] >= 0) continue;
        const used = new Uint8Array(stateCount);
        const visited = new Uint8Array(classCount);
        used[anchorEnd] = 1;
        const back = returnCosts(5, used, visited, anchorEnd, forbiddenClasses);
        for (let period = firstPeriod; period <= lastPeriod; ++period) {
            searchPeriod(period, 5, anchor, anchorEnd, back, used, visited, byPeriod[period], forbiddenClasses);
        }
        console.error("Completed relay contact", anchor.map(digit => digit + 1).join(""));
    }
}

if (relay) {
    auditRelay(relay);
} else {
    for (let longest = onlyRun ?? 0; longest <= (onlyRun ?? 5); ++longest) auditWithAnchor(longest);
}
for (let period = firstPeriod; period <= lastPeriod; ++period) {
    const {nodes, raw, found} = byPeriod[period];
    console.log(JSON.stringify({
        period, minScore, onlyRun, relay, nodes, raw, cycles: Object.fromEntries(found),
    }));
}
