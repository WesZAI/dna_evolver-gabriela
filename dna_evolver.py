
# DNA Evolver with Freeze Logic – LOVEWES Edition (by Gabriela 💙)

import random
import string
import tkinter as tk

TARGET = "LOVEWES"
GENE_LENGTH = len(TARGET)
ALPHABET = list(string.ascii_uppercase)
GENE_SIZE = 40
SPACING = 10

class GeneticDNAVisualizer:
    def __init__(self, root):
        self.root = root
        self.generation = 0
        self.current = self.random_chrom()
        self.freeze_mask = [False] * GENE_LENGTH
        self.mutated = self.mutate(self.current)
        self.finished = False

        self.canvas = tk.Canvas(root, width=600, height=260, bg="#111111")
        self.canvas.pack(pady=10)

        self.label_gen = tk.Label(root, text="Generation: 0", font=("Arial", 14), fg="white", bg="#111111")
        self.label_gen.pack(pady=5)

        self.button_frame = tk.Frame(root, bg="#111111")
        self.button_frame.pack(pady=10)

        self.btn_yes = tk.Button(self.button_frame, text="✅ Accept", command=self.accept, width=15, bg="lightgreen")
        self.btn_yes.grid(row=0, column=0, padx=5)

        self.btn_no = tk.Button(self.button_frame, text="❌ Reject", command=self.reject, width=15, bg="tomato")
        self.btn_no.grid(row=0, column=1, padx=5)

        self.btn_freeze = tk.Button(self.button_frame, text="❄️ Freeze", command=self.freeze, width=15, bg="cyan")
        self.btn_freeze.grid(row=0, column=2, padx=5)

        self.btn_done = tk.Button(self.button_frame, text="/ Done", command=self.finish, width=10, bg="lightblue")
        self.btn_done.grid(row=0, column=3, padx=5)

        self.update_canvas()

    def random_chrom(self):
        return [random.choice(ALPHABET) for _ in range(GENE_LENGTH)]

    def display(self, chrom):
        return "".join(chrom)

    def mutate(self, chrom):
        mutated = chrom.copy()
        unfrozen_wrong = [i for i in range(GENE_LENGTH) if not self.freeze_mask[i] and chrom[i] != TARGET[i]]
        if unfrozen_wrong:
            i = random.choice(unfrozen_wrong)
            choices = [c for c in ALPHABET if c != chrom[i]]
            mutated[i] = random.choice(choices)
        return mutated

    def draw_dna(self, base, chrom, y, label):
        x_start = (600 - (GENE_LENGTH * (GENE_SIZE + SPACING))) // 2
        for i, gene in enumerate(chrom):
            if self.freeze_mask[i]:
                color = "#00ffff"  # frozen gene
            elif gene == TARGET[i]:
                color = "#44ff44"  # correct match
            elif gene != base[i]:
                color = "#ffff44"  # changed gene
            else:
                color = "#ff4444"  # unchanged, incorrect
            x = x_start + i * (GENE_SIZE + SPACING)
            self.canvas.create_oval(x, y, x + GENE_SIZE, y + GENE_SIZE, fill=color, outline="white")
            self.canvas.create_text(x + GENE_SIZE // 2, y + GENE_SIZE // 2, text=gene, fill="black", font=("Courier", 16, "bold"))
        self.canvas.create_text(300, y - 20, text=label, fill="white", font=("Arial", 12, "bold"))

    def update_canvas(self):
        self.canvas.delete("all")
        self.draw_dna(self.current, self.current, 50, "Current Chromosome")
        self.draw_dna(self.current, self.mutated, 130, "Mutation Proposal")
        self.label_gen.config(text=f"Generation: {self.generation}")

    def accept(self):
        if self.finished:
            return
        self.current = self.mutated
        self.generation += 1
        self.mutated = self.mutate(self.current)
        self.update_canvas()
        if self.display(self.current) == TARGET and all(self.freeze_mask):
            self.canvas.create_text(300, 230, text="🎉 Target Reached & Frozen!", fill="gold", font=("Arial", 16, "bold"))
            self.disable_buttons()

    def reject(self):
        if self.finished:
            return
        self.mutated = self.mutate(self.current)
        self.generation += 1
        self.update_canvas()

    def freeze(self):
        if self.finished:
            return
        for i in range(GENE_LENGTH):
            if not self.freeze_mask[i] and self.mutated[i] == TARGET[i]:
                self.freeze_mask[i] = True
                self.current[i] = self.mutated[i]
        self.update_canvas()

    def finish(self):
        for i in range(GENE_LENGTH):
            if self.mutated[i] == TARGET[i]:
                self.freeze_mask[i] = True
        self.canvas.create_text(300, 230, text="/ Done – Genes Frozen", fill="skyblue", font=("Arial", 14, "bold"))
        self.finished = True
        self.disable_buttons()

    def disable_buttons(self):
        self.btn_yes.config(state="disabled")
        self.btn_no.config(state="disabled")
        self.btn_freeze.config(state="disabled")
        self.btn_done.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    root.title("DNA Evolver – LOVEWES")
    root.configure(bg="#111111")
    app = GeneticDNAVisualizer(root)
    root.mainloop()
