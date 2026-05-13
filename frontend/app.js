const { createApp } = Vue;
const apiBase = "http://127.0.0.1:5000";

createApp({
  data() {
    return {
      notes: [],
      title: "",
      content: "",
      message: "",
      messageType: "success",
      loading: false,
    };
  },
  methods: {
    async fetchNotes() {
      this.loading = true;
      this.message = "";

      try {
        const response = await fetch(`${apiBase}/notes`);
        if (!response.ok) {
          throw new Error("Unable to load notes");
        }

        const payload = await response.json();
        this.notes = payload.notes || [];
      } catch (error) {
        this.message = error.message;
        this.messageType = "error";
      } finally {
        this.loading = false;
      }
    },
    async createNote() {
      this.message = "";
      const title = this.title.trim();
      const content = this.content.trim();

      if (!title || !content) {
        this.message = "Title and content are required.";
        this.messageType = "error";
        return;
      }

      try {
        const response = await fetch(`${apiBase}/notes`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ title, content }),
        });

        const payload = await response.json();

        if (!response.ok) {
          throw new Error(payload.error || "Create note failed");
        }

        this.title = "";
        this.content = "";
        this.message = "Note created successfully.";
        this.messageType = "success";
        await this.fetchNotes();
      } catch (error) {
        this.message = error.message;
        this.messageType = "error";
      }
    },
  },
  mounted() {
    this.fetchNotes();
  },
}).mount("#app");
