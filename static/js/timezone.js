// Keep the Matches query date aligned with the browser's IANA timezone.
const userTimezone = Intl.DateTimeFormat().resolvedOptions().timeZone;
const url = new URL(window.location.href);
const currentTimezone = url.searchParams.get('timezone');

if (userTimezone && currentTimezone !== userTimezone) {
    url.searchParams.set('timezone', userTimezone);
    window.location.replace(url.toString());
}
