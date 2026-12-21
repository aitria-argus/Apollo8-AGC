# 確かめの記録（Argus ξ: 言語を変える道（中間の言語 IR を経由する））

原文の言語 agc → python。このコードは Argus が K3-10 で組み上げ、下の確かめを流したもの（2026-12-21 05:12 UTC）。

## 確かめたこと

| 確かめ | 結果 |
|---|---|
| 書き出したコードの読み直し（φ）: KG③ の置き場所と同じ | 一致 3611・違う 0 |
| c1 原文 ⇔ 組み替える前の IR | not_run 140 |
| c2 組み替える前 ⇔ 組み替えた IR | equal 139・incomplete 1 |
| c3 組み替えた IR ⇔ 書き出したコード | equal 139・incomplete 1 |
| 入力の列が届いた命令 | 6242 / 28097（22.2%） |

## まだ確かめていないこと

下の所は振る舞いが同じだと言えていません（食い違いが見つかったのではなく、比べていない）。

- **ir_equiv_not_run**（c1:140 列）: 140 列（例 keys_v37e00e）: 正解を取り込んでいない（持ち主の決定）
- **ir_equiv_incomplete**（c2:E/ONLINE VERBTAB/VBRQEXEC#VB30）: {"a": {"hole": {"kind": "no_instruction", "detail": "番地 0o2 に命令が無い"}, "stopped": "hole"}, "b": {"hole": {"kind": "no_instruction", "detail": "番地 0o2 に命令が無い"}, "stopped": "hole"}}
- **ir_equiv_incomplete**（c3:E/ONLINE VERBTAB/VBRQEXEC#VB30）: {"a": {"hole": {"kind": "no_instruction", "detail": "番地 0o2 に命令が無い"}, "stopped": "hole"}, "b": {"hole": {"kind": "no_instruction", "detail": "番地 0o2 に命令が無い"}, "stopped": "hole"}}
- **ir_unreached**（python）: 入力の列が届かない: 関数 2434・一部だけ 290（全 3374）、命令 21855 / 28097（例: Colossus237.AGC_BLOCK_TWO_SELF-CHECK.-1CHK, Colossus237.AGC_BLOCK_TWO_SELF-CHECK.0EBANK, Colossus237.AGC_BLOCK_TWO_SELF-CHECK.17TO20）
