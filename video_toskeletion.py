"""Convert a local video into a black-background OpenPose skeleton video."""

import argparse
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


def main():
    parser = argparse.ArgumentParser(
        description="OpenPoseで動画を黒背景の骨格動画に変換します。"
    )
    parser.add_argument("video", type=Path, help="入力動画のパス")
    parser.add_argument(
        "--openpose-dir", required=True, type=Path,
        help="binとmodelsを含むOpenPoseフォルダ",
    )
    parser.add_argument(
        "--net-resolution", metavar="-1x256",
        help="姿勢推定の解像度。省略時はOpenPoseの既定値を使用します。",
    )
    args = parser.parse_args()

    video = args.video.expanduser().resolve()
    root = args.openpose_dir.expanduser().resolve()
    executable = root / "bin" / "OpenPoseDemo.exe"
    models = root / "models"
    body_model = models / "pose" / "body_25" / "pose_iter_584000.caffemodel"
    output = video.with_name(video.stem + "_skeleton.avi")

    if args.net_resolution and not re.fullmatch(r"(?:-1|[1-9]\d*)x[1-9]\d*", args.net_resolution):
        parser.error("--net-resolution は -1x256 のように指定してください。")
    if not video.is_file():
        parser.error(f"入力動画が見つかりません: {video}")
    if not executable.is_file():
        parser.error(f"OpenPoseDemo.exeが見つかりません: {executable}")
    if not body_model.is_file() or body_model.stat().st_size == 0:
        parser.error(f"BODY_25のモデルが見つからないか空です: {body_model}")
    if output.exists():
        parser.error(f"出力先に同名のファイルがあります: {output}")

    try:
        with TemporaryDirectory(prefix="openpose-", dir=video.parent) as work_dir:
            temporary_output = Path(work_dir) / output.name
            command = [
                str(executable),
                "--video", str(video),
                "--model_folder", str(models),
                "--model_pose", "BODY_25",
                "--disable_blending",
                "--write_video", str(temporary_output),
                "--display", "0",
            ]
            if args.net_resolution:
                command.extend(["--net_resolution", args.net_resolution])

            print(f"変換を開始します: {video}", flush=True)
            subprocess.run(command, cwd=root, check=True)

            if not temporary_output.is_file() or temporary_output.stat().st_size == 0:
                raise SystemExit("OpenPoseが骨格動画を書き出しませんでした。")
            temporary_output.rename(output)
    except KeyboardInterrupt:
        raise SystemExit("変換を中断しました。") from None
    except subprocess.CalledProcessError as error:
        raise SystemExit(
            f"OpenPoseで変換に失敗しました（終了コード {error.returncode}）。"
            "直前のOpenPoseのエラーを確認してください。"
        ) from None
    except OSError as error:
        raise SystemExit(f"動画の変換または保存に失敗しました: {error}") from None

    print(f"保存しました: {output}")


if __name__ == "__main__":
    main()
