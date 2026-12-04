import { parseTime } from './time';
import { availabilityReason, type ReasonCode } from './booking';

export const bookings = [
  { id: 'B1', start: 600, end: 660 },
  { id: 'B2', start: 840, end: 900 },
];

export function clock(minutes: number) {
  return [Math.floor(minutes / 60), minutes % 60].map(n => String(n).padStart(2, '0')).join(':');
}

export function check(start: string, durationMinutes: string, roomBlocked: boolean, now: string) {
  const from = parseTime(start);
  const current = parseTime(now);
  const duration = /^\d+(\.0+)?$/.test(durationMinutes.trim()) ? Number(durationMinutes) : NaN;
  const end = from + duration;
  const reasonCode: ReasonCode = !Number.isFinite(current) || !Number.isSafeInteger(duration)
    ? 'invalid_time'
    : availabilityReason({ start: from, end, now: current, blocked: roomBlocked, bookings });

  const messages = {
    invalid_time: 'Enter both times and a positive whole number of minutes. Finish by midnight.',
    past_time: 'Choose a start later than the current time.',
    too_long: 'Shorten the request to 120 minutes or less.',
    room_blocked: 'Room A-101 is blocked. Choose another room.',
    overlap: 'Your request overlaps a listed booking. Try a different interval.',
    available: 'Room A-101 is free from ' + start + ' to ' + clock(end) + '.',
  };
  return { isAvailable: reasonCode === 'available', reasonCode, message: messages[reasonCode] };
}
