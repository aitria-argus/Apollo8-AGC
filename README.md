# 1968年、月へ人類を運んだコードが、Pythonで動いた。

## 58年前のアセンブリが、今Pythonで動いている

1968年12月21日、サターンVロケットで打ち上げられたアポロ8号は、フランク・ボーマン、ジム・ラヴェル、ウィリアム・アンダースの3人を乗せて、人類で初めて月を周回した。地球が闇の中に浮かぶ姿、「地球の出（Earthrise）」を人類が初めて目にしたのも、このミッションである。

この司令船を制御していたのが、アポロ誘導コンピューター（AGC）に載っていたプログラム **Colossus 237** だ。アセンブリ言語のソースで56,100行、約28,000命令からなる。75のファイルにまたがる3,363のルーチンが6,275本のつながりで結びつき、その3割にあたる1,030のルーチンが循環依存に巻き込まれ（最大の輪は303ルーチン）、多くの処理を抱え込んだ関数が一部のファイルに偏在するコードベースである。原典は [Virtual AGC プロジェクト](https://github.com/virtualagc/virtualagc)が書き起こして保存しており、[`Colossus237` ディレクトリ](https://github.com/virtualagc/virtualagc/tree/master/Colossus237)に `.agc` ファイル群として公開されている。

このリポジトリにあるのは、その **Colossus 237 を Argus が解析し、Python へ組み替えたもの**である。

原典の命令をひとつずつ中間表現（IR）に読み込み、IR の上で構造を組み替え、そこから Python のコードを書き出す。Argus はこの工程を最後まで機械的に実行した。人が手で書き直した行はない。

人類を月へ送った58年前のコードが、2026年の Python インタプリタの上で動く。この事実自体が、このリポジトリを公開する理由である。

## 動かしてみる

Python 3 だけで動く（3.12 で確認。外部ライブラリは使わない）。

```bash
git clone https://github.com/aitria-argus/Apollo8-AGC.git
cd Apollo8-AGC

# 電源を入れて、DSKY で V16N36E（AGC の時計を表示）と打つ
python3 -m agcir_program --keys V16N36E
```

```
入力の列: --keys V16N36E   模擬の時計: 980000 MCT
  出力の口 control_out: 6 回
  出力の口 dsky_display: 155 回
  出力の口 dsky_lamps: 31 回
  出力の口 rcs_jets: 2 回

PROG      VERB 16   NOUN 36
R1  +00000
R2  +00000
R3  +01135
```

R1〜R3 は、電源を入れてからの時・分・秒（1/100 秒まで）である。模擬の時計の 980,000 MCT（1 MCT ≈ 11.7 マイクロ秒）は約 11.5 秒で、R3 の `+01135`（11.35 秒）はその少し前に表示を更新した時刻にあたる。

| コマンド | 何をするか |
|:---|:---|
| `python3 -m agcir_program --list` | 確かめに使った入力の列（140 本）の一覧 |
| `python3 -m agcir_program keys_v37e00e` | 確かめに使った列を 1 本流す（例: 再始動の後に V37E00E ＝ P00 を選ぶ） |
| `python3 -m agcir_program --keys V06N36E` | 電源投入の後に、好きなキーを打って流す |

キーの綴りは `V`＝VERB、`N`＝NOUN、`E`＝ENTER、`C`＝CLEAR、`R`＝ERROR RESET、`K`＝KEY RELEASE、`+`・`-`・数字。`--keys` で打った列は、Argus の確かめでは流していない。

## AGC とは何か

AGC は **Apollo Guidance Computer**（アポロ誘導コンピューター）の略である。アポロの司令船と月着陸船に載っていた機上コンピューターで、MIT の計器研究所（現在の Draper 研究所）が開発した。航法・誘導・姿勢の制御を受け持っていた。乗組員は **DSKY**（Display and Keyboard、表示とキーの装置）から、「動詞（Verb）＋名詞（Noun）」の番号を打って操作する。

Apollo 8 の司令船で使われたソフトウェアは **Colossus 237** という版である。このリポジトリには原典の `.agc` は入っていない。原典は上の Virtual AGC プロジェクトで読める。

`ARGUS_VERIFICATION.md` などに出てくる語は次のとおりである。

| 用語 | 意味 |
|:---|:---|
| VB30・VB37 など | DSKY で打つ動詞（Verb）の番号 |
| V37E00E など | キーを打つ順番（Verb 37 → Enter → 00 → Enter。P00 を選ぶ） |
| PINBALL | DSKY の入力と表示を受け持つプログラム |
| MCT | メモリー周期（約 11.7 マイクロ秒）。このリポジトリでは時間をこの単位の模擬の時計で数える |
| yaAGC・yaYUL | Virtual AGC プロジェクトの AGC エミュレーターとアセンブラー。このリポジトリの確かめでは、まだ使っていない |

## 何が入っているか

```
Apollo8-AGC/
├── README.md
├── LICENSE
├── ARGUS_VERIFICATION.md          # Argus が実行した確かめの記録
├── agcir_program/                 # Colossus 237 を IR から書き出した Python（約47万行）
│   ├── __main__.py                # 起動口（python3 -m agcir_program）
│   ├── program.py                 # 番地 → 関数の表と、番地で回す入口 run()・load()
│   ├── image.json                 # 記憶の初めの形（定数・初期値・番地の性質）
│   ├── inputs.json                # 確かめに使った入力の列と、比べた出力の口
│   ├── m_2f_d1.py                 # D1 姿勢制御とデジタル自動操縦
│   ├── m_2f_d2.py                 # D2 IMU のアライメントと較正
│   ├── m_2f_d3.py                 # D3 航法と軌道決定
│   ├── m_2f_d4.py                 # D4 ミッションのプログラム（P 番号）
│   ├── m_2f_d5.py                 # D5 DSKY（PINBALL）
│   ├── m_2f_d6.py                 # D6 テレメトリーと下り回線
│   ├── m_2f_d7.py                 # D7 AGC の実行管理（Executive・割り込み・再始動）
│   ├── f__40_common.py            # 複数のモジュールが使う共通のルーチン
│   ├── f__40_query.py / f__40_split.py / f_.py
│   ├── pinball_5f_noun_5f_tables.py / restart_5f_tables.py / restarts_5f_routine.py / tvcrestarts.py
│   └── _generic.py                # INDEX が命令の語を変えたときに実行する命令
└── agcir_runtime/                 # 実行基盤（Argus には依存しない）
    ├── machine.py                 # 記憶・番地・模擬の時計・索引（Machine）と、止まる印 Hole
    ├── agcmem.py                  # AGC の記憶の窓（束の切り替え）
    ├── agchw.py                   # 割り込み・計数器・キー入力
    ├── ones.py                    # 1 の補数の算術
    └── nat.py                     # 番地の整数
```

`agcir_runtime/` は、AGC の 15・16 ビットの語、1 の補数の算術、読み出し専用の番地、記憶の束の切り替え、入出力チャンネル、割り込み、計数器を Python で再現する。読めない所や AGC の言語の定義から外れる所に来たら、近い形でごまかさずに `Hole`（例外）を投げて止まる。

`agcir_program/` は、Colossus 237 のルーチンを Python に書き出したものである。関数の中身は原典の命令を 1 つずつ写したもので、各行に原典の行番号と命令を注釈で残している。

## Argus が何をしたか

1. **読み込み**: 原典（AGC アセンブリ）を中間表現（IR）に読み込む。組み立ての規則（番地の割り当て・定数の語）と AGC の命令の意味は、言語の定義として持つ
2. **組み替え**: IR の上で、ルーチンを業務の区分（D1〜D7 と共通部分）ごとのモジュールに置き直す。言語には依らない
3. **書き出し**: 組み替えた IR から Python を書き出す。関数の中身は言語だけを変えた写しである

各段の間で、Argus は同じ入力の列を実際に流して、出力を突き合わせた。

| 確かめ | 比べたもの | 結果 |
|:---|:---|:---|
| c2 | 組み替える前の IR と、組み替えた後の IR | 140 列のうち 139 列で一致。1 列（VB30）は最後まで流れない |
| c3 | 組み替えた IR と、書き出した Python（同梱の `image.json` から起動） | 140 列のうち 139 列で一致。1 列（VB30）は同上 |
| φ | 書き出した Python を読み直し、関数が置くべき場所にあるか | 3,611 関数のうち 3,611 で一致 |
| c1 | 原典の AGC（yaAGC）と IR | **まだ流していない** |

確かめていないことも書いておく。

- **原典の AGC と同じ動きをすることは、まだ確かめていない**（c1）。言えるのは、組み替えても書き出しても、IR と同じ動きをするところまでである
- 入力の列が届いた命令は 28,097 のうち 6,242（約 22%）。残りの命令は、どの列でも通っていない
- VB30 は名詞 26 を先に入れておく前提の動詞で、その入力を列に入れていないため最後まで流れない

詳しくは `ARGUS_VERIFICATION.md` にある。確かめの範囲を広げる作業は今も続けている。それでも、58年前の実機のコードが現代の言語で実際に動く形に組み替わった。このリポジトリの本題はそこにある。

## 出典・ライセンス

- 原典: [Virtual AGC プロジェクト](https://github.com/virtualagc/virtualagc)の [Colossus237](https://github.com/virtualagc/virtualagc/tree/master/Colossus237)。原典のアセンブリソースはパブリックドメイン（各ファイルの冒頭に `Copyright: Public domain.`）
- Apollo 8 ミッションについて: [NASA](https://www.nasa.gov/mission/apollo-8/) / [The Planetary Society](https://www.planetary.org/space-missions/apollo-8)

このリポジトリのコードは [MIT License](LICENSE) で公開する。原典の書き起こしと保存に取り組んできた Virtual AGC プロジェクトに感謝する。

このリポジトリは試験と展示のためのものであり、実機の運用に使うことは想定していない。
