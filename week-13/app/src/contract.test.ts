import { expect, test } from 'vitest';
import { bookings, check } from './contract';

const cases = [
  ['11:30','60','available'], ['10:30','60','overlap'],
  ['11:30','60','room_blocked'], ['11:30','0','invalid_time'],
  ['11:30','121','too_long'], ['08:00','30','past_time'],
  ['13:00','60','available'],
];
test('T1–T8 in order', () => {
  cases.forEach(([start,duration,expected],i) => {
    const r = check(start,duration,i===2,'09:00');
    console.log('T'+(i+1), r.reasonCode, r.isAvailable, r.message);
    expect(r.reasonCode).toBe(expected);
    expect(r.isAvailable).toBe(expected==='available');
    expect(r.message.length).toBeGreaterThan(0);
  });
  expect(bookings).toEqual([{id:'B1',start:600,end:660},{id:'B2',start:840,end:900}]);
  console.log('T8 unchanged', JSON.stringify(bookings));
});
test.each([
  ['09:00','121','past_time'], ['23:00','60','available'],
  ['23:00','61','invalid_time'], ['12:00','120','available'],
  ['11:30','1.5','invalid_time'], ['11:30','-1','invalid_time'],
  ['11:30','<b>','invalid_time'], ['11:30','','invalid_time'],
  ['24:00','5','invalid_time'], ['14:30','15','overlap'],
])('%s + %s', (start,duration,code) => {
  expect(check(start,duration,false,'09:00').reasonCode).toBe(code);
});

test('C3: 121 minutes is too_long and gives the limit and next step', () => {
  const result = check('11:30', '121', false, '09:00');
  expect(result.reasonCode).toBe('too_long');
  expect(result.message).toContain('121 minutes');
  expect(result.message).toContain('Choose 120 minutes or less');
});
