def optimal_page_replacement(pages, frame_size):
    frames = []
    page_faults = 0

    print("\nOptimal Page Replacement Process:")
    for i, page in enumerate(pages):
        if page not in frames:
            if len(frames) < frame_size:
                frames.append(page)
            else:
                future_uses = []
                for fpage in frames:
                    if fpage in pages[i+1:]:
                        future_uses.append(pages[i+1:].index(fpage))
                    else:
                        future_uses.append(float('inf'))
                index_to_replace = future_uses.index(max(future_uses))
                frames[index_to_replace] = page
            page_faults += 1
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

    optimal_page_replacement(pages, frame_size)
