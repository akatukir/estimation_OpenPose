# OpenPose 骨格動画変換

ローカルの動画を読み込み、OpenPoseで検出した人物の骨格を黒背景に描画します。結果は入力と同じフォルダに `元の名前_skeleton.avi` として保存します。

2024年度の地域情報PBLで行った骨格動画の作成を、動画パスから実行できるPythonツールとして再実装したものです。

## 動作環境

- Windows、PowerShell、Python 3.7以降
- Windows向けOpenPose（`OpenPoseDemo.exe` と依存ファイル）
- OpenPoseのBODY_25学習済みモデル

PythonからOpenPoseの実行ファイルを呼び出します。Python側は標準ライブラリのみを使用します。GPUやドライバーの要件は、入手したOpenPoseのビルドに従ってください。

## 1. OpenPoseをセットアップする

1. [OpenPose公式リリース](https://github.com/CMU-Perceptual-Computing-Lab/openpose/releases)のWindows向け配布ファイルを展開します。以下では `C:\openpose` を使います。
2. `C:\openpose\bin\OpenPoseDemo.exe` があることを確認します。
3. 配布物の手順に従ってモデルを取得します。BODY_25モデルがなければ、[公式手順](https://github.com/CMU-Perceptual-Computing-Lab/openpose/blob/master/doc/installation/1_prerequisites.md)の「BODY_25 model」から取得し、下記の場所に保存します。公式配布先が502を返す場合は、[Hugging Faceのミラー](https://huggingface.co/camenduru/openpose/blob/f4a22b0e6fa2a4a2b1e2d50bd589e8bb11ebea7c/models/pose/body_25/pose_iter_584000.caffemodel)の Download から取得できます。

```text
C:\openpose\
├── bin\
│   └── OpenPoseDemo.exe
└── models\
    └── pose\
        └── body_25\
            ├── pose_deploy.prototxt
            └── pose_iter_584000.caffemodel
```

配布物に含まれる他のファイルも、展開時の配置のまま使います。

## 2. 動画を変換する

PowerShellで `video_to_skeleton.py` のあるフォルダを開きます。動画とOpenPoseのパスを自分の環境に合わせて変更してください。

```powershell
python .\video_to_skeleton.py "C:\Videos\input.mp4" --openpose-dir "C:\openpose"
```

成功すると `C:\Videos\input_skeleton.avi` ができます。出力先フォルダへの書き込み権限が必要です。同名のファイルがある場合は、リネームまたは移動してから再実行します。

## 3. 処理が遅い場合

最初は1〜2秒の動画で動作を確認します。推定の解像度を下げると処理負荷を抑えられます。遠くの人物や小さな動きは検出しづらくなることがあるので、出力を見て調整してください。

```powershell
python .\video_to_skeleton.py "C:\Videos\input.mp4" --openpose-dir "C:\openpose" --net-resolution=-1x256
```

## トラブルシューティング

| 症状 | 確認すること |
| --- | --- |
| `OpenPoseDemo.exe` が見つからない | `--openpose-dir` には `bin` と `models` がある親フォルダを指定します。 |
| `Caffe trained model file not found` | `models\pose\body_25` にモデル本体があるか確認します。 |
| 出力が黒一色 | 人物が大きく映る短い動画を試し、低い推定解像度を指定している場合はオプションを外して比較します。 |
| 処理途中で止まったように見える | 短い動画で確認します。中断後、以前の版で生成した同名の出力がある場合は移動して再試行します。 |

## GitHubで共有する

1. GitHubで新しいリポジトリを作成します。例は `openpose-video-to-skeleton` です。
2. `README.md`、`video_to_skeleton.py`、`.gitignore` をリポジトリのルートに追加します。
3. 採用担当者がサインインなしで閲覧する必要がある場合は、公開範囲を確認してからリポジトリのURLを提出資料に貼ります。

このリポジトリに含めるのは変換用スクリプトと手順です。OpenPose本体、学習済みモデル、研究の撮影動画は各自のローカル環境で扱います。OpenPoseの利用条件は[公式ライセンス](https://github.com/CMU-Perceptual-Computing-Lab/openpose/blob/master/LICENSE)を参照してください。
