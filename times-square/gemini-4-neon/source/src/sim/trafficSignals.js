/**
 * Synchronized Manhattan Midtown Traffic Signal Controller.
 * Models NYC's classic Avenue vs. Crosstown alternating signal cycles + WALK / DON'T WALK phases.
 *
 * Cycle = 38 seconds:
 *   [0.0 .. 20.0):  Avenues GREEN, Crosstown RED  (NS pedestrians WALK for first 14s, flash 6s)
 *   [20.0 .. 23.0): Avenues YELLOW, Crosstown RED
 *   [23.0 .. 24.5): ALL RED (NYC clearance)
 *   [24.5 .. 34.5): Crosstown GREEN, Avenues RED  (EW pedestrians WALK for first 7s, flash 3s)
 *   [34.5 .. 37.0): Crosstown YELLOW, Avenues RED
 *   [37.0 .. 38.0): ALL RED
 */

export const SIGNAL_CYCLE = 38.0;

export class TrafficSignalSystem {
  constructor() {
    this.time = 4.0; // Start mid-avenue-green so 7th Ave traffic is already flowing lively on frame 1!
  }

  update(dt) {
    this.time = (this.time + dt) % SIGNAL_CYCLE;
  }

  /**
   * Returns signal state at a given cross-street index (subtle Manhattan green-wave offset by Z).
   * @param {number} streetZ - Z coordinate of intersection
   */
  getPhase(streetZ = 0) {
    // Subtle southbound green wave along 7th Ave (~1.6s per block)
    const blockIdx = Math.round((streetZ + 200) / 80);
    const localT = ((this.time - blockIdx * 1.4) % SIGNAL_CYCLE + SIGNAL_CYCLE) % SIGNAL_CYCLE;

    let ave = 'red';    // 'green' | 'yellow' | 'red'
    let cross = 'red';
    let pedCrossAve = 'dont';   // pedestrians crossing 7th Ave (E-W crosswalks): WALK when crosstown is green!
    let pedCrossStreet = 'dont'; // pedestrians crossing 42nd..47th (N-S crosswalks): WALK when avenue is green!

    if (localT < 20.0) {
      ave = 'green';
      pedCrossStreet = localT < 14.0 ? 'walk' : (Math.floor(localT * 2.5) % 2 === 0 ? 'flash' : 'off');
    } else if (localT < 23.0) {
      ave = 'yellow';
    } else if (localT < 24.5) {
      // all-red clearance
    } else if (localT < 34.5) {
      cross = 'green';
      pedCrossAve = localT < 31.0 ? 'walk' : (Math.floor(localT * 2.5) % 2 === 0 ? 'flash' : 'off');
    } else if (localT < 37.0) {
      cross = 'yellow';
    }

    return { ave, cross, pedCrossAve, pedCrossStreet, localT };
  }
}
