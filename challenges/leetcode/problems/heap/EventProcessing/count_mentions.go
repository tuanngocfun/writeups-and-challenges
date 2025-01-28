package countmentions

import (
	"sort"
	"strconv"
	"strings"
)

func CountMentions(numberOfUsers int, events [][]string) []int {
	type offlineUser struct {
		timestamp int
		id        int
	}

	onlineUsers := make(map[int]bool)
	for i := 0; i < numberOfUsers; i++ {
		onlineUsers[i] = true
	}

	mentions := make([]int, numberOfUsers)
	offlineHeap := make([]offlineUser, 0)

	sort.Slice(events, func(i, j int) bool {
		timestampI, _ := strconv.Atoi(events[i][1])
		timestampJ, _ := strconv.Atoi(events[j][1])
		if timestampI == timestampJ {
			return events[i][0] == "OFFLINE"
		}
		return timestampI < timestampJ
	})

	for _, event := range events {
		eventType := event[0]
		timestamp, _ := strconv.Atoi(event[1])
		data := event[2]

		for len(offlineHeap) > 0 && offlineHeap[0].timestamp <= timestamp {
			user := offlineHeap[0]
			onlineUsers[user.id] = true
			offlineHeap = offlineHeap[1:]
		}

		if eventType == "OFFLINE" {
			userId, _ := strconv.Atoi(data)
			onlineUsers[userId] = false
			offlineHeap = append(offlineHeap, offlineUser{timestamp + 60, userId})
			sort.Slice(offlineHeap, func(i, j int) bool {
				return offlineHeap[i].timestamp < offlineHeap[j].timestamp
			})
		} else if eventType == "MESSAGE" {
			if data == "ALL" {
				for i := 0; i < numberOfUsers; i++ {
					mentions[i]++
				}
			} else if data == "HERE" {
				for userId := range onlineUsers {
					if onlineUsers[userId] {
						mentions[userId]++
					}
				}
			} else {
				users := strings.Split(data, " ")
				for _, user := range users {
					if strings.HasPrefix(user, "id") {
						userId, _ := strconv.Atoi(user[2:])
						mentions[userId]++
					}
				}
			}
		}
	}

	return mentions
}

