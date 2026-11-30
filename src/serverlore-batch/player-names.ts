/** In-world usernames, not shot or rig IDs. Unnamed players in the scripts
 * get production names; mobs stay unlabeled. Keep aliases stable across cuts. */
const usernames: ReadonlyMap<string,string> = new Map([
  ['narrator','Alex'], ['aboard','Alex'],
  ['sela','Sela'], ['vale','Vale'], ['nia','Nia'], ['kit','Kit'], ['ivo','Ivo'],
  ['guard1','Rowan'], ['guard2','Mira'], ['pal','Finn'],
  ['owner','Owner'], ['new','Jules'], ['new2','Remy'],
]);

export function playerNameTag(id:string, override?:string|false) {
  return override === false ? undefined : override ?? usernames.get(id);
}
