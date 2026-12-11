import { parseTime } from './time';
import { availabilityReason, type ReasonCode } from './booking';

export const ROOM = {
  id: 'a101',
  name: 'Room A-101',
  bookings: [{ start: 600, end: 660 }],
};

type AvailabilityRequest = {
  start: string;
  end: string;
  now: string;
  endOfDay: boolean;
  blocked: boolean;
  bookings: Parameters<typeof availabilityReason>[0]['bookings'];
};

type AvailabilityResult =
  | { available: null; error: string }
  | { available: boolean; reasonCode: ReasonCode; error: '' };

export function checkRoomAvailability({
  start,
  end,
  now,
  endOfDay,
  blocked,
  bookings,
}: AvailabilityRequest): AvailabilityResult {
  if (!start || !now || (!end && !endOfDay)) {
    return { available: null, error: 'Fill in the current time, the start and the end.' };
  }

  const startMinutes = parseTime(start);
  const endMinutes = endOfDay || end === '24:00' ? 1440 : parseTime(end);
  const current = parseTime(now);
  if (![startMinutes, endMinutes, current].every(Number.isFinite)) {
    return { available: null, error: 'Enter valid times in HH:MM format.' };
  }
  if (!(startMinutes < endMinutes)) {
    return { available: null, error: 'The end time must be after the start time.' };
  }

  const reasonCode = availabilityReason({
    start: startMinutes,
    end: endMinutes,
    now: current,
    blocked,
    bookings,
  });

  return { available: reasonCode === 'available', reasonCode, error: '' };
}
