import { ArrowRight } from 'lucide-react';
import { Disclosure, Gain } from './components';
import { money, number } from './domain';
import type { Analysis, DecisionEvidence, DecisionReview, Snapshot, Transfer } from './domain';

function RoleEvidence({ evidence }: { evidence: DecisionEvidence }) {
  const percent = (value: number | null) => value === null ? '—' : number(value * 100, 0) + '%';
  return <span className="decision-evidence">
    <span>xP <b>{number(evidence.predicted_points, 2)}</b></span><span>Avail. <b>{percent(evidence.availability)}</b></span>
    <span>60+ min <b>{percent(evidence.sixty_minute_rate)}</b></span>
    <span>xGI/90 <b>{number(evidence.xgi_per90, 2)}</b></span>{evidence.penalties_order === 1 && <span><b>Listed first penalty taker</b></span>}
  </span>;
}

export function LineupReview({ review, snapshot, gw, captain, onPlayer }: {
  review: DecisionReview | undefined; snapshot: Snapshot; gw: number; captain: number;
  onPlayer: (id: number) => void;
}) {
  if (!review) return <p className="notice">Recalculate your team to see close calls, captain alternatives and Bench Boost estimates.</p>;
  const players = new Map(snapshot.players.map(player => [player.player_code, player]));
  const name = (code: number) => players.get(code)?.web_name || 'Unknown player';
  const link = (code: number) => <button type="button" className="text-button decision-player" onClick={() => onPlayer(code)}>{name(code)}</button>;
  const close = review.swaps[0];
  return <section className="lineup-review" aria-label="Decision review">
    <div className="section-heading"><h2>Decision review</h2><span className="caption">GW{gw}</span></div>
    <p className="caption">Model picks are the baseline. Review close forecasts using role, recent minutes and late team news.</p>
    {review.availability_flags.length > 0 && <div className="decision-warning"><strong>Check minutes or availability</strong><div>{review.availability_flags.map(code => <span key={code}>{link(code)}</span>)}</div></div>}
    <div className="review-metrics"><div><span>Bench projection</span><strong>{number(review.bench_points)} <small>pts</small></strong></div><div><span>With Bench Boost</span><strong>{number(review.boost_points)} <small>pts</small></strong></div></div>
    <p className="caption">Gross estimate for all 15 plus captain, before autosubs or hits. Check chip availability in FPL.</p>
    {close && <div className="review-highlight"><strong>Close call:</strong> {link(close.in_player_code)} over {link(close.out_player_code)} costs just {number(close.forecast_cost, 2)} projected points.{close.reasons.length > 0 && <span className="caption">{close.reasons.join('; ')}.</span>}</div>}
    <Disclosure title={`Lineup close calls (${review.swaps.length})`}>
      {review.swaps.length === 0 ? <p className="caption">No legal single swap costs 0.5 points or less in the model.</p> : <>
        <p className="caption">Each alternative is a separate legal swap, with the best captain for that XI. Review rather than blindly override.</p>
        <ul className="decision-list">{review.swaps.map(swap => <li key={`${swap.in_player_code}-${swap.out_player_code}`}>
          <div className="decision-choice"><strong>Start {link(swap.in_player_code)}</strong><span>{number(swap.forecast_cost, 2)} pts cost</span></div>
          <RoleEvidence evidence={swap.incoming_evidence}/>
          <div className="decision-choice"><span>Bench {link(swap.out_player_code)}</span></div><RoleEvidence evidence={swap.outgoing_evidence}/>
          <p>{swap.reasons.join('; ') || 'Close forecast. Compare team news and role.'}{swap.captain_player_code !== undefined && swap.captain_player_code !== captain && <> · Captain {link(swap.captain_player_code)}</>}</p>
        </li>)}</ul>
      </>}
    </Disclosure>
    <Disclosure title={`Captain alternatives (${review.captains.length})`}>
      <div className="decision-choice"><strong>Model captain: {link(captain)}</strong></div><RoleEvidence evidence={review.captain_evidence}/>
      {review.captains.length === 0 ? <p className="caption">No other eligible starter is available for comparison.</p> : <ul className="decision-list">{review.captains.map(choice => <li key={choice.player_code}>
        <div className="decision-choice"><strong>{link(choice.player_code)}</strong><span>{number(choice.forecast_cost, 2)} pts behind</span></div><RoleEvidence evidence={choice.evidence}/>
        <p>{choice.forecast_cost > 1 ? 'Clear model gap. Only reconsider with strong additional evidence.' : choice.reasons.join('; ') || 'Compare attacking role, penalties, fixture and team news.'}</p>
      </li>)}</ul>}
    </Disclosure>
    <p className="caption">Availability is a forecast factor; 60+ min and xGI are historical indicators, not certainty.</p>
  </section>;
}

function StrategyOption({ title, transfer, gw, boost, sameAsBest, onTransfer }: { title: string; transfer: Transfer; gw: number; boost?: boolean; sameAsBest?: boolean; onTransfer: (transfer: Transfer) => void }) {
  const gain = boost ? transfer.bench_boost_gains?.[String(gw)] : transfer.weighted_gain;
  return <div className="strategy-option"><h3>{title}</h3><div className="decision-choice"><strong>{transfer.out} <ArrowRight size={14} aria-label="to"/> {transfer.in}</strong>{gain !== undefined && <Gain value={gain}/>}</div>
    <p className="caption">{boost ? `GW${gw} full-squad gain` : 'Weighted XI + captain gain'} · Bank {money(transfer.bank_after)}</p>
    {boost && <p className="caption">Normal weighted gain {number(transfer.weighted_gain, 2)} pts</p>}
    {sameAsBest ? <p className="caption">Same move as the model’s top transfer.</p> : <button type="button" className="text-button" onClick={() => onTransfer(transfer)}>Preview this transfer</button>}
  </div>;
}

export function TransferStrategy({ analysis, gw, onTransfer }: { analysis: Analysis; gw: number; onTransfer: (transfer: Transfer) => void }) {
  const strategy = analysis.strategy;
  if (!strategy) return null;
  const boost = strategy.bench_boost_transfers[String(gw)];
  const route = strategy.two_week_plan;
  const best = analysis.transfers[0];
  const sameAsBest = (transfer: Transfer) => best?.in_player_code === transfer.in_player_code && best.out_player_code === transfer.out_player_code;
  return <section className="transfer-strategy">
    <div className="section-heading"><h2>Strategy options</h2></div>
    <div className="strategy-option"><h3>Roll a transfer</h3><p className="caption">No change, no hit. Useful if you want more flexibility or are waiting on news.</p></div>
    {strategy.funding_transfer ? <StrategyOption title="Release funds" transfer={strategy.funding_transfer} gw={gw} sameAsBest={sameAsBest(strategy.funding_transfer)} onTransfer={onTransfer}/> : <p className="caption">No move frees £0.3m or more for at most one weighted point lost.</p>}
    {boost ? <StrategyOption title={`Bench Boost · GW${gw}`} transfer={boost} gw={gw} boost sameAsBest={sameAsBest(boost)} onTransfer={onTransfer}/> : <p className="caption">No legal one-transfer improvement to the selected week's Bench Boost projection.</p>}
    {route && <div className="strategy-option"><h3>Model two-week route</h3><div className="decision-choice"><strong>GW{route.first_week}: {route.first.out} <ArrowRight size={14} aria-label="to"/> {route.first.in}</strong></div><p className="caption">Bank {money(route.first.bank_after)} after first move</p><div className="decision-choice"><strong>GW{route.second_week}: {route.second.out} <ArrowRight size={14} aria-label="to"/> {route.second.in}</strong></div><div className="decision-choice"><span>Combined weighted gain</span><Gain value={route.weighted_gain}/></div><p className="caption">Final bank {money(route.bank_after)}. Fixed prices, shortlisted routes; reassess before the second deadline.</p><button type="button" className="text-button" onClick={() => onTransfer(route.first)}>Preview first transfer</button></div>}
    <p className="caption">Scenarios are alternatives, not instructions to combine them. The app does not know your free transfers or chip inventory.</p>
  </section>;
}
