import argparse
import sqlite3
import time

visitedChatgpt=False

parser = argparse.ArgumentParser(
                    prog='Chatgpt rejecter',
                    description='Rejects chatgpt')

parser.add_argument('dbfile')
args = parser.parse_args()

print(f"Using database file {args.dbfile}")

try:

    con = sqlite3.connect(args.dbfile)
    cur = con.cursor()


    # Upon first connection to the database, store the timestamp of the last website that was visited
    res = cur.execute("SELECT MAX(visit_date) from moz_historyvisits")
    lastTimeStamp = res.fetchone()[0]

    while not visitedChatgpt:


        # store timestamp for later. Convert to microseconds for compatibility with firefox database
        timeAtLoopStart = time.time()*1e6

        # loop sleep
        time.sleep(1)

        # Check all the URLs that were visited since lastTimeStamp
        res = cur.execute("""
            SELECT COUNT(*)
            FROM moz_historyvisits
            INNER JOIN moz_places
            ON moz_historyvisits.place_id = moz_places.id
            WHERE moz_places.url LIKE '%chatgpt%'
            AND visit_date > {timestamp}
        """.format(timestamp=lastTimeStamp))

        if res.fetchone()[0]>0:
            visitedChatgpt=True

        # Update the timestamp of the last time we checked
        lastTimeStamp=timeAtLoopStart


except:
    con.close()
    raise



