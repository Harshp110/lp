def lru_page_replacement(pages, frame_size):
    frames = []
    page_faults = 0

    print("\nLRU Page Replacement Process:")
    for page in pages:
        if page not in frames:
            if len(frames) < frame_size:
                frames.append(page)
            else:
                # Remove least recently used (first in the list)
                frames.pop(0)
                frames.append(page)
            page_faults += 1
        else:
            # Move the recently used page to the end (most recent)
            frames.remove(page)
            frames.append(page)
        print(f"Page {page} -> Frames: {frames}")

    # ---------- Enhanced Display ----------
    total_hits = len(pages) - page_faults
    print("\n--- Summary ---")
    print(f"Page Faults : {page_faults}")
    print(f"Page Hits   : {total_hits}")
    print(f"Final Frames: {frames}\n")


if __name__ == "__main__":
    ref_str_input = input("Enter the reference string (space-separated page numbers): ")
    pages = list(map(int, ref_str_input.strip().split()))
    frame_size = int(input("Enter the number of frames: "))

    lru_page_replacement(pages, frame_size)
