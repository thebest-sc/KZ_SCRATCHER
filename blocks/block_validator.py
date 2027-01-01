class BlockValidator:
    def validate(self, blocks):
        errors = []
        for block_id, block in blocks.items():
            if block.get("next") and block["next"] not in blocks:
                errors.append(f"Missing next block from {block_id}")
            if block.get("parent") and block["parent"] not in blocks:
                errors.append(f"Missing parent block for {block_id}")
        return errors
