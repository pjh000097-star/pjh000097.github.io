# 부록 (Appendices)

## 픽업 테이블 (Pickup Table)

!pickup()

## 야생 포켓몬 지니고 있던 도구 (Wild Held Items)

일부 야생 포켓몬은 야생에서 조우했을 때 일정 확률로 도구를 지니고 있습니다. 선두 포켓몬의 특성이 복안(Compoundeyes)인 경우, 각 도구의 등장 확률이 각각 60%, 20%, 5%로 증가합니다.

!wildheld()

## 채굴 도구 확률 (Mining Item Probabilities)

다음 표는 채굴 바위에서 각 도구가 생성될 확률을 나열한 것입니다:

mine() (일단 제외합니다. 코드 상의 불일치 때문에 이 버전에 채굴이 실제로 구현되어 있긴 한지 의문이 드네요)

## 전체 패스워드 목록 (Full Password List)

게임이 처음이시라면 이 목록을 읽지 않는 것을 권장합니다. 처음 플레이할 때는 추가 파일(readme)에 있는 패스워드만으로도 보통 충분하며, 이 목록은 매우 포괄적이어서 일부 게임플레이 요소를 스포일러하기 때문입니다. 그럼에도 불구하고, 모든 패스워드와 그 효과를 아래에 적어두었습니다:

### 편의성 패스워드 (Quality of Life Passwords)

- **easyhms / nohms / hmitems / notmxneeded**: 포켓몬이 기술을 배우고 있지 않아도 상호작용 및 파티 화면을 통해 필드 기술을 사용할 수 있게 합니다.
- **earlyincu**: 최대한 빨리 보육원(Daycare) 부양기에 접근할 수 있게 합니다.
- **nopoisondam / antidote**: 필드에서의 독 데미지를 비활성화합니다.
- **nodamageroll / norolls / rolls**: 모든 데미지 난수를 고정하여 배틀의 변동성을 줄입니다.
- **freemegaz**: 게임 시작부터 메가Z링(Mega-Z Ring)을 사용할 수 있게 합니다.
- **freeexpall**: 게임 시작부터 학습장치(Exp. All)를 얻을 수 있게 합니다.
- **powerpack**: 게임 시작부터 노력치(EV) 성장을 위한 파워 도구들을 받을 수 있게 합니다.
- **shinycharm / earlyshiny**: 게임 시작부터 빛나는부적(Shiny Charm)을 얻을 수 있게 합니다.
- **mintyfresh / mintpack**: 게임 시작부터 각 성격 민트 5개씩이 담긴 묶음을 얻을 수 있게 합니다.

### 난이도 패스워드 (Difficulty Passwords)

- **litemode / noevs / emptyevs**: 모든 적의 노력치(EV)와 개체값(IV)이 0으로 설정됩니다.
- **nopenny**: 트레이너 배틀에서 획득하는 돈이 66% 감소합니다.
- **fullevs**: 모든 적의 노력치(EV)가 252로 설정됩니다.
- **noitems**: 배틀 중 가방에서 상처약이나 X공격 같은 도구를 사용하는 것을 방지합니다.
- **nuzlocke / locke / permadeath**: 플레이어의 포켓몬이 기절하면, 더 이상 부활시킬 수 없습니다.
- **moneybags / richboy / doublemoney**: 트레이너에게서 받는 돈이 2배가 됩니다.
- **fullivs / 31ivs / allivs / mischievous**: 플레이어 포켓몬의 모든 개체값(IV)을 31로 설정합니다. *온라인 교환이 비활성화됩니다*.
- **emptyivs / 0ivs / noivs**: 플레이어 포켓몬의 모든 개체값(IV)을 0으로 설정합니다.
- **leveloffset / setlevel / flatlevel**: 게임 내 모든 트레이너의 레벨에 더해질 정수([-99, 99] 범위)를 지정할 수 있게 합니다.
- **percentlevel / levelpercent**: 게임 내 모든 트레이너의 레벨에 백분율로 곱해질 음이 아닌 정수([0, 999] 범위)를 지정할 수 있게 합니다.
- **stopitems**: 적 트레이너가 배틀 중 상처약이나 X공격 같은 가방 도구를 사용하는 것을 방지합니다.
- **stopgains**: 배틀 후 플레이어 포켓몬이 노력치(EV)를 획득하는 것을 방지합니다.
- **noexp / zeroexp / 0exp**: 플레이어 포켓몬이 경험치를 획득하는 것을 방지합니다.
- **flatevs / 85evs**: 모든 적 포켓몬의 모든 능력치 노력치(EV)가 85가 됩니다.
- **noevcap / gen2mode**: 플레이어 포켓몬이 모든 능력치에서 252 노력치(EV)에 도달할 수 있게 합니다. *온라인 배틀 및 교환이 비활성화됩니다*.

### 기타 패스워드 (Shenanigan Passwords)

- **eeveepls**: 플레이어가 이브이(Eevee)를 스타팅 포켓몬으로 얻을 수 있게 해줍니다.
- **prisonbreak**: 플레이어가 모노두(Deino)를 스타팅 포켓몬으로 얻을 수 있게 해줍니다.
- **gen5weather**: 날씨가 교체되거나 취소되지 않는 한 영원히 지속됩니다.
- **betamemes / monoamelia**: 플레이어의 직접적인 경험을 위해 남겨두는 것이 좋습니다.

### 일괄 패스워드 (Bulk Passwords)

일괄 패스워드는 기본적으로 위에 나열된 패스워드들의 모음입니다. 하나를 사용하면 포함된 모든 패스워드가 활성화됩니다. 패스워드 모음에 온라인을 비활성화하는 패스워드가 포함되어 있다면, 일괄 패스워드 역시 동일하게 작동하므로 유의하시기 바랍니다.

- **casspack / goodtaste**: noitems, fullivs, easyhms, norolls
- **easymode**: fullivs, moneybags, litemode, stopitems
- **hardmode**: noitems, nopenny, fullevs, emptyivs
- **qol**: easyhms, earlyincu, nopoisondam, freeexpall