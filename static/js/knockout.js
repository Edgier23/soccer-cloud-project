document.addEventListener("DOMContentLoaded", () => {

    const results = document.getElementById("knockout-results");

    const roundLinks = document.querySelectorAll(
        "[data-knockout-round]"
    );

    if (!results || !roundLinks.length) {
        return;
    }

    // Browser cache for loaded rounds.
    const roundCache = new Map();

    let activeRequest = null;
    let requestVersion = 0;

    // Cache the initially rendered round.
    const initialLink = document.querySelector(
        "[data-knockout-round].active"
    );

    if (initialLink) {
        roundCache.set(
            initialLink.dataset.knockoutUrl,
            results.innerHTML
        );
    }

    async function loadRound(link, updateHistory = true) {

        const url = link.dataset.knockoutUrl;

        const version = ++requestVersion;

        if (activeRequest) {
            activeRequest.abort();
            activeRequest = null;
        }

        roundLinks.forEach(item => {
            item.classList.remove("active");
            item.removeAttribute("aria-current");
        });

        link.classList.add("active");
        link.setAttribute("aria-current", "page");

        if (updateHistory) {
            window.history.pushState(
                { knockout: true },
                "",
                url
            );
        }

        // Already loaded: render immediately.
        if (roundCache.has(url)) {
            results.innerHTML = roundCache.get(url);
            return;
        }

        const controller = new AbortController();
        activeRequest = controller;

        results.innerHTML = `
            <p class="knockout-empty">
                Loading matches...
            </p>
        `;

        try {

            const partialUrl = new URL(url, window.location.origin);

            partialUrl.searchParams.set("partial", "1");

            const response = await fetch(partialUrl, {
                signal: controller.signal,
                headers: {
                    "X-Requested-With": "XMLHttpRequest"
                }
            });

            if (!response.ok) {
                throw new Error("Unable to load knockout round.");
            }

            const html = await response.text();

            if (version !== requestVersion) {
                return;
            }

            roundCache.set(url, html);
            results.innerHTML = html;

        } catch (error) {

            if (error.name === "AbortError") {
                return;
            }

            if (version !== requestVersion) {
                return;
            }

            results.innerHTML = `
                <p class="knockout-empty">
                    Unable to load matches. Please try again.
                </p>
            `;

        } finally {

            if (activeRequest === controller) {
                activeRequest = null;
            }
        }
    }

    roundLinks.forEach(link => {

        link.addEventListener("click", event => {

            event.preventDefault();
            loadRound(link);

        });

    });

    window.addEventListener("popstate", () => {

        const currentUrl = window.location.href;

        const matchingLink = Array.from(roundLinks).find(
            link => link.dataset.knockoutUrl === currentUrl
        );

        if (matchingLink) {
            loadRound(matchingLink, false);
        } else {
            window.location.reload();
        }

    });

});