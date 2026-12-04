import { expect, test } from 'vitest';
import { checkRoomAvailability } from './roomAvailability';
import { availabilityReason } from './booking';

const request = {
  start: '11:15', end: '12:00', now: '09:00',
  endOfDay: false, blocked: false, bookings: [],
};

test('R1 reject a minute field that would roll into another hour', () => {
  for (const change of [{start:'10:75'}, {end:'11:60'}, {now:'08:60'}]) {
    expect(checkRoomAvailability({...request, ...change}).available).toBeNull();
  }
  expect(checkRoomAvailability({...request,start:'23:30',endOfDay:true}).available).toBe(true);
});

test('R2 reject impossible clocks and fractional numeric endpoints', () => {
  const valid = {start:675,end:720,now:540,blocked:false,bookings:[]};
  for (const change of [{now:-1},{now:1440},{now:NaN},{now:540.5},{start:675.5},{end:720.5}]) {
    expect(availabilityReason({...valid,...change})).toBe('invalid_time');
  }
  expect(availabilityReason({...valid,start:1380,end:1440})).toBe('available');
});
