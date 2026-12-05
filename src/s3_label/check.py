"""Stage 3 check: hand-check / agreement.

Owner:  P1
Input:  config.S3_OUT, config.MANUAL_LABELS
Output: config.S3_AGREEMENT
"""
import config


def run(in_path=config.S3_OUT, manual_path=config.MANUAL_LABELS, out_path=config.S3_AGREEMENT):
    print("s3_label.check: not implemented yet")
    return


if __name__ == "__main__":
    run()
